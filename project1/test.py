identify = {
    "name": "Andhika August Farnaz",
    "nickname": "Dhika",
    "age": 20,
    "hobby": ["coding", "gaming", "exercise"],
    "skills": {
        "programming": ["Python", "JavaScript", "C++"],
        "web_development": ["HTML", "CSS", "React"],
        "data_analysis": ["Pandas", "NumPy", "Matplotlib"]
    }
}
umur = identify['age'] + 2

identify["yahaha"] = "yahaha"

print(f"Nama: {identify['name']}"
      f"\nNama Panggilan: {identify['nickname']}"
      f"\nUmur: {umur} tahun"
      f"\nHobi: {', '.join(identify['hobby'])}"
      f"\nKeahlian Pemrograman: {', '.join(identify['skills']['programming'])}"
      f"\nPengembangan Web: {', '.join(identify['skills']['web_development'])}"
      f"\nAnalisis Data: {', '.join(identify['skills']['data_analysis'])}"
      f"\n{type(identify)}"
      f"\n{len(identify)}"
      f"\n{identify['yahaha']}"
      )   