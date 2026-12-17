"""
Program Deteksi Jumlah Angka Menggunakan Jari Tangan (1 - 10) Akurat
Menggunakan OpenCV dan MediaPipe Hands.

Peningkatan Akurasi:
1. Invariant terhadap rotasi & kemiringan tangan (menggunakan proyeksi vektor sumbu telapak tangan).
2. Deteksi jempol berbasis anatomi telapak tangan (berfungsi akurat untuk tangan kiri & kanan).
3. Mendukung variasi gestur angka 1-5 untuk 1 tangan dan 6-10 untuk 2 tangan.
4. Visualisasi ujung jari interaktif (Hijau untuk jari terbuka, Abu-abu untuk jari terlipat).
5. Stabilisasi anti-jitter responsif (latensi sangat rendah < 50ms).
"""

import os
import sys
import time
import math
from datetime import datetime
from collections import deque

# Sembunyikan pesan log internal Qt & TensorFlow agar output terminal bersih
os.environ['QT_LOGGING_RULES'] = 'qt.qpa.fonts.warning=false;*.warning=false'
os.environ['GLOG_minloglevel'] = '2'

import cv2
import numpy as np
import mediapipe as mp


def hitung_jarak_2d(p1, p2):
    """Menghitung jarak Euclidean 2D antara dua titik."""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def deteksi_status_jari(landmarks):
    """
    Mendeteksi status kelima jari (terbuka/tertutup) secara akurat.
    Menggunakan proyeksi vektor berbasis kerangka anatomi telapak tangan,
    sehingga tetap akurat meskipun tangan miring atau sedikit miring ke samping.
    """
    # Titik pergelangan tangan & pangkal jari (MCP)
    w = np.array([landmarks[0].x, landmarks[0].y])
    m_idx = np.array([landmarks[5].x, landmarks[5].y])   # Pangkal telunjuk
    m_mid = np.array([landmarks[9].x, landmarks[9].y])   # Pangkal jari tengah
    m_rng = np.array([landmarks[13].x, landmarks[13].y]) # Pangkal jari manis
    m_pky = np.array([landmarks[17].x, landmarks[17].y]) # Pangkal kelingking

    # 1. Vektor Sumbu Panjang Tangan (dari pergelangan ke pangkal jari tengah)
    v_hand = m_mid - w
    len_hand = np.linalg.norm(v_hand) + 1e-6
    v_hand_u = v_hand / len_hand

    # 2. Vektor Lebar Telapak (dari pangkal kelingking ke pangkal telunjuk -> arah sisi jempol)
    v_palm = m_idx - m_pky
    len_palm = np.linalg.norm(v_palm) + 1e-6
    v_palm_u = v_palm / len_palm

    status = {}

    # ---------------------------------------------------------
    # A. CEK 4 JARI: Telunjuk, Tengah, Manis, Kelingking
    # ---------------------------------------------------------
    finger_configs = [
        ('Telunjuk', 5, 6, 7, 8),
        ('Tengah', 9, 10, 11, 12),
        ('Manis', 13, 14, 15, 16),
        ('Kelingking', 17, 18, 19, 20),
        ('Jempol', 2, 3, 4, 4)  # Jempol akan diperiksa secara terpisah
    ]

    for nama, mcp_idx, pip_idx, dip_idx, tip_idx in finger_configs:
        mcp = np.array([landmarks[mcp_idx].x, landmarks[mcp_idx].y])
        pip = np.array([landmarks[pip_idx].x, landmarks[pip_idx].y])
        tip = np.array([landmarks[tip_idx].x, landmarks[tip_idx].y])

        # Jarak dari pergelangan tangan (wrist)
        d_tip_w = np.linalg.norm(tip - w)
        d_pip_w = np.linalg.norm(pip - w)

        # Jarak dari pangkal jari (mcp)
        d_tip_mcp = np.linalg.norm(tip - mcp)
        d_pip_mcp = np.linalg.norm(pip - mcp)

        # Proyeksi sepanjang sumbu panjang telapak tangan
        proj_tip = np.dot(tip - w, v_hand_u)
        proj_pip = np.dot(pip - w, v_hand_u)

        # Jari dinyatakan TERBUKA jika:
        # 1. Tip lebih jauh dari wrist dibanding pip
        # 2. Tip lebih jauh dari mcp dibanding pip
        # 3. Tip terproyeksi lebih maju di sepanjang orientasi tangan
        terbuka = (d_tip_w > d_pip_w) and (d_tip_mcp > d_pip_mcp) and (proj_tip > proj_pip)
        status[nama] = bool(terbuka)

    # ---------------------------------------------------------
    # B. CEK JEMPOL (Thumb)
    # ---------------------------------------------------------
    t_mcp = np.array([landmarks[2].x, landmarks[2].y])
    t_ip = np.array([landmarks[3].x, landmarks[3].y])
    t_tip = np.array([landmarks[4].x, landmarks[4].y])

    # 1. Rentangan jempol ke samping (misal saat angka 5, 4 terlipat, atau gestur L)
    proj_tip_side = np.dot(t_tip - m_pky, v_palm_u)
    proj_ip_side = np.dot(t_ip - m_pky, v_palm_u)
    d_tip_pky = np.linalg.norm(t_tip - m_pky)
    d_ip_pky = np.linalg.norm(t_ip - m_pky)

    jempol_ke_samping = (proj_tip_side > proj_ip_side) and (d_tip_pky > d_ip_pky * 1.02)

    # 2. Rentangan jempol ke atas (gestur thumbs up / acungan jempol)
    proj_tip_up = np.dot(t_tip - w, v_hand_u)
    proj_ip_up = np.dot(t_ip - w, v_hand_u)
    d_tip_w = np.linalg.norm(t_tip - w)
    d_ip_w = np.linalg.norm(t_ip - w)

    jempol_ke_atas = (proj_tip_up > proj_ip_up) and (d_tip_w > d_ip_w * 1.05) and (proj_tip_up > len_hand * 0.75)

    status['Jempol'] = bool(jempol_ke_samping or jempol_ke_atas)

    return status


def gambar_overlay_transparan(img, x, y, w, h, warna_bg, alpha=0.8):
    """Menggambar kotak semi-transparan untuk latar UI."""
    sub_img = img[y:y+h, x:x+w]
    rect = np.full(sub_img.shape, warna_bg, dtype=np.uint8)
    cv2.addWeighted(sub_img, 1.0 - alpha, rect, alpha, 1.0, sub_img)


def main():
    print("=" * 65)
    print(" PROGRAM PENDETEKSI JUMLAH JARI 1 - 10 (AKURAT & REAL-TIME)")
    print("=" * 65)
    print("Petunjuk:")
    print(" - Rentangkan jari di depan webcam untuk menghitung angka 1 - 10.")
    print(" - 1 Tangan: Menghitung angka 1 sampai 5.")
    print(" - 2 Tangan: Menghitung angka 6 sampai 10 (atau kombinasi 2 tangan).")
    print(" - Tekan tombol [S] untuk mengambil screenshot.")
    print(" - Tekan tombol [Q] atau [ESC] untuk keluar.")
    print("=" * 65)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[INFO] Mencoba membuka kamera indeks 1...")
        cap = cv2.VideoCapture(1)

    if not cap.isOpened():
        print("[ERROR] Kamera tidak dapat dibuka! Pastikan kamera terpasang.")
        sys.exit(1)

    # Atur resolusi kamera
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    # Inisialisasi MediaPipe Hands dengan parameter optimal
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        model_complexity=1,
        min_detection_confidence=0.6,
        min_tracking_confidence=0.6
    )

    # Buffer smoothing ringan (3 frame) untuk kestabilan tanpa lag
    buffer_total = deque(maxlen=3)

    # Parameter visualisasi ujung jari
    tip_map = [
        ('Jempol', 4),
        ('Telunjuk', 8),
        ('Tengah', 12),
        ('Manis', 16),
        ('Kelingking', 20)
    ]

    prev_time = time.time()
    notif_text = ""
    notif_time = 0

    nama_jendela = "Deteksi Jumlah Jari 1-10 (Akurat)"
    cv2.namedWindow(nama_jendela, cv2.WINDOW_NORMAL)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[INFO] Aliran video kamera berhenti.")
            break

        # Efek cermin agar arah gerakan tangan pengguna alami
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        # Konversi BGR ke RGB untuk MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)

        total_frame_ini = 0
        info_per_tangan = []

        if results.multi_hand_landmarks:
            # Urutkan tangan dari kiri layar ke kanan layar
            tangan_terurut = []
            for hand_landmarks in results.multi_hand_landmarks:
                pos_x = sum(lm.x for lm in hand_landmarks.landmark) / len(hand_landmarks.landmark)
                tangan_terurut.append((pos_x, hand_landmarks))
            tangan_terurut.sort(key=lambda t: t[0])

            for idx, (_, hand_landmarks) in enumerate(tangan_terurut):
                status_jari = deteksi_status_jari(hand_landmarks.landmark)
                jumlah_tangan = sum(status_jari.values())
                total_frame_ini += jumlah_tangan

                jari_aktif = [nama for nama, aktif in status_jari.items() if aktif]
                info_per_tangan.append((f"Tangan {idx + 1}", jumlah_tangan, jari_aktif))

                # Gambar rangka sendi tangan
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    mp_draw.DrawingSpec(color=(240, 220, 150), thickness=2, circle_radius=3),
                    mp_draw.DrawingSpec(color=(255, 255, 255), thickness=2)
                )

                # Gambar indikator ujung jari (Hijau menyala = Buka, Abu-abu = Tutup)
                for nama_j, tip_idx in tip_map:
                    lm = hand_landmarks.landmark[tip_idx]
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    is_open = status_jari[nama_j]

                    if is_open:
                        # Lingkaran hijau menyala ganda
                        cv2.circle(frame, (cx, cy), 10, (0, 255, 0), -1)
                        cv2.circle(frame, (cx, cy), 14, (0, 255, 120), 2)
                        # Nama jari di samping ujung jari
                        cv2.putText(frame, nama_j, (cx + 12, cy + 4),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 200), 1, cv2.LINE_AA)
                    else:
                        cv2.circle(frame, (cx, cy), 5, (90, 90, 110), -1)

                # Kotak pembatas (Bounding Box) tiap tangan
                xs = [int(lm.x * w) for lm in hand_landmarks.landmark]
                ys = [int(lm.y * h) for lm in hand_landmarks.landmark]
                x1, x2 = max(0, min(xs) - 20), min(w, max(xs) + 20)
                y1, y2 = max(0, min(ys) - 25), min(h, max(ys) + 20)

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 210, 255), 2)
                label_box = f"Tangan {idx + 1}: {jumlah_tangan} Jari"
                (lw, lh), _ = cv2.getTextSize(label_box, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                cv2.rectangle(frame, (x1, y1 - lh - 10), (x1 + lw + 10, y1), (0, 210, 255), -1)
                cv2.putText(frame, label_box, (x1 + 5, y1 - 6),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (15, 15, 15), 2, cv2.LINE_AA)

        # Stabilisasi angka
        buffer_total.append(total_frame_ini)
        angka_tampil = max(set(buffer_total), key=buffer_total.count)

        # ----------------- TAMPILAN HUD ATAS -----------------
        header_h = 115
        gambar_overlay_transparan(frame, 12, 12, w - 24, header_h, (20, 20, 25), alpha=0.82)
        cv2.rectangle(frame, (12, 12), (w - 12, 12 + header_h), (80, 80, 90), 1)

        # Kartu Angka Besar
        badge_size = 95
        bx, by = 22, 22

        if 1 <= angka_tampil <= 10:
            badge_bg = (30, 185, 80)     # Hijau cerah
            badge_border = (255, 255, 255)
            badge_text_col = (255, 255, 255)
        else:
            badge_bg = (55, 55, 65)      # Abu-abu
            badge_border = (120, 120, 130)
            badge_text_col = (210, 210, 210)

        cv2.rectangle(frame, (bx, by), (bx + badge_size, by + badge_size), badge_bg, -1)
        cv2.rectangle(frame, (bx, by), (bx + badge_size, by + badge_size), badge_border, 2)

        angka_str = str(angka_tampil)
        f_scale = 2.5 if len(angka_str) == 1 else 1.9
        (tw, th), _ = cv2.getTextSize(angka_str, cv2.FONT_HERSHEY_DUPLEX, f_scale, 3)
        tx = bx + (badge_size - tw) // 2
        ty = by + (badge_size + th) // 2
        cv2.putText(frame, angka_str, (tx, ty), cv2.FONT_HERSHEY_DUPLEX, f_scale, badge_text_col, 3, cv2.LINE_AA)

        # Teks Judul & Rincian di Header
        ix = bx + badge_size + 20
        if 1 <= angka_tampil <= 10:
            cv2.putText(frame, f"ANGKA TERDETEKSI: {angka_tampil} JARI", (ix, 52),
                        cv2.FONT_HERSHEY_DUPLEX, 0.9, (0, 255, 210), 2, cv2.LINE_AA)
        else:
            cv2.putText(frame, "DETEKSI JARI (1 - 10)", (ix, 52),
                        cv2.FONT_HERSHEY_DUPLEX, 0.9, (220, 220, 220), 2, cv2.LINE_AA)

        if info_per_tangan:
            detail_teks = "  |  ".join([f"{nama}: {cnt} jari" for nama, cnt, _ in info_per_tangan])
            cv2.putText(frame, f"Rincian: {detail_teks}", (ix, 84),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (245, 245, 245), 1, cv2.LINE_AA)

            daftar_semua = []
            for _, _, l_jari in info_per_tangan:
                daftar_semua.extend(l_jari)
            if daftar_semua:
                str_jari = ", ".join(daftar_semua)
                cv2.putText(frame, f"Jari aktif: {str_jari}", (ix, 110),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.52, (180, 215, 255), 1, cv2.LINE_AA)
        else:
            cv2.putText(frame, "Arahkan 1 atau 2 tangan ke kamera (1 - 10 jari)", (ix, 86),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (160, 170, 185), 1, cv2.LINE_AA)

        # FPS di Pojok Kanan Atas
        now = time.time()
        fps = 1.0 / (now - prev_time + 1e-6)
        prev_time = now
        cv2.putText(frame, f"FPS: {int(fps)}", (w - 120, 48),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, (180, 180, 180), 1, cv2.LINE_AA)

        # Notifikasi (Misal Screenshot)
        if time.time() - notif_time < 2.5 and notif_text:
            nw = 420
            nx = (w - nw) // 2
            ny = h - 90
            gambar_overlay_transparan(frame, nx, ny, nw, 42, (0, 140, 70), alpha=0.9)
            cv2.putText(frame, notif_text, (nx + 20, ny + 27),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2, cv2.LINE_AA)

        # Status Bar Bawah
        footer_h = 36
        gambar_overlay_transparan(frame, 0, h - footer_h, w, footer_h, (12, 12, 16), alpha=0.88)
        petunjuk_bawah = "[Q / ESC] Keluar   |   [S] Tangkapan Layar   |   Rentang: 1 - 10 Jari"
        cv2.putText(frame, petunjuk_bawah, (20, h - 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.52, (210, 210, 220), 1, cv2.LINE_AA)

        cv2.imshow(nama_jendela, frame)

        # Input Keyboard
        key = cv2.waitKey(1) & 0xFF
        if key in (ord('q'), ord('Q'), 27):
            print("[INFO] Program dihentikan.")
            break
        elif key in (ord('s'), ord('S')):
            os.makedirs("screenshots", exist_ok=True)
            waktu_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_screenshot = f"screenshots/jari_{angka_tampil}_{waktu_str}.png"
            cv2.imwrite(file_screenshot, frame)
            notif_text = f"Tersimpan: {os.path.basename(file_screenshot)}"
            notif_time = time.time()
            print(f"[INFO] Tangkapan layar tersimpan: {file_screenshot}")

    hands.close()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
