from pyscript import document
import numpy as np
import matplotlib.pyplot as plt

# ---------------- ATTENDANCE TRACKER ----------------

days = []
absences = []

def displaying(event):

    day = document.getElementById("dayOfTheWeek").value

    absence_input = document.getElementById("absences").value

    if absence_input == "":
        return

    absence = int(absence_input)

    days.append(day)
    absences.append(absence)

    plt.figure(figsize=(6,4))

    plt.plot(days, np.array(absences), marker='o')

    plt.title("Weekly Attendance")
    plt.xlabel("Day")
    plt.ylabel("Absences")

    plt.grid(True)

    plt.show()
    # ---------------- CLASSMATE SYSTEM ----------------

class Classmate:

    def __init__(self, name, section, favorite_subject):

        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):

        return f"{self.name} | Section: {self.section} | Favorite Subject: {self.favorite_subject}"


allowed_subjects = [
    "PE", "TLE", "Math", "English", "Science",
    "ICT", "VE", "Music", "Filipino", "CAT", "Social Studies"
]


# EMERALD CLASS LIST
classmates = [

    Classmate("Margaux J. Alotaya", "Emerald", "Math"),
    Classmate("David Andrew K. Alwit", "Emerald", "Science"),
    Classmate("Shean Terrenze O. Aquino", "Emerald", "English"),
    Classmate("Opdesh S. Brar", "Emerald", "Social Studies"),
    Classmate("Cen Mar Gabriel D. Chavez", "Emerald", "ICT"),
    Classmate("Reese Blesilda W. Chua", "Emerald", "Science"),
    Classmate("Samuel Joshua De Los Santos", "Emerald", "PE"),
    Classmate("Carl Jaden M. Estabillo", "Emerald", "Math"),
    Classmate("Janinna Arelie F. Faner", "Emerald", "Music"),
    Classmate("Lesvie Mae A. Fernandez", "Emerald", "Music"),
    Classmate("Benjamin Miguel B. Gale", "Emerald", "PE"),
    Classmate("Joshua Melroy Garcia", "Emerald", "Science"),
    Classmate("Ekamnoor K. Gill", "Emerald", "Math"),
    Classmate("Simrat Kaur", "Emerald", "English"),
    Classmate("Lewis Ezekiel B. Laeda", "Emerald", "Social Studies"),
    Classmate("Alyza Kate O. Lusica", "Emerald", "ICT"),
    Classmate("Sophia Issabel C. Macala", "Emerald", "Science"),
    Classmate("Zaia Chryzelle D. Macas", "Emerald", "Music"),
    Classmate("Kaitlin Pia G. Maranan", "Emerald", "Music"),
    Classmate("Padme Havilah A. Montemayor", "Emerald", "Science"),
    Classmate("Hanna Yasmin M. Musor", "Emerald", "English"),
    Classmate("Wilwen Benedict P. Omnes", "Emerald", "Math"),
    Classmate("Rochel M. Oreiro", "Emerald", "Social Studies"),
    Classmate("Travis Reiley Platon", "Emerald", "ICT"),
    Classmate("Aion P. Ramirez", "Emerald", "Science"),
    Classmate("Matt Sky L. Razonable", "Emerald", "PE"),
    Classmate("Eris Russell I. Salvador", "Emerald", "Science"),
    Classmate("Toni Rianne M. Salvador", "Emerald", "Music"),
    Classmate("Lucilind A. Silleza", "Emerald", "Music"),
    Classmate("Kushdeep S. Tiwari", "Emerald", "Math"),
    Classmate("Sofia Leona S. Villanueva", "Emerald", "Science")

]


def add_classmate(event):

    name = document.getElementById("classmate1").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value.title()

    output = document.getElementById("output")

    if name == "" or section == "" or subject == "":

        output.innerHTML += "<p>⚠️ Fill out all fields.</p>"

        return

    if subject not in allowed_subjects:

        output.innerHTML += "<p>❌ Invalid subject.</p>"

        return

    classmates.append(
        Classmate(name, section, subject)
    )

    output.innerHTML += f"<p>✅ {name} added successfully!</p>"


def show_classmates(event):

    output = document.getElementById("output")

    output.innerHTML = ""

    for student in classmates:

        output.innerHTML += f"""
        <div class='student-card'>
            {student.introduce()}
        </div>
        """