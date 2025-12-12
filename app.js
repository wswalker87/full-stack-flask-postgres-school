async function loadStudents() {
  const response = await fetch("http://127.0.0.1:8000/students")
  const students = await response.json()
  console.log(students)

  const container = document.getElementById("students")

  for (const student of students) {
    console.log(student)
    const p = document.createElement("p")
    p.textContent = `${student.first_name}`
    container.appendChild(p)
  }
}

loadStudents()

async function loadTeachers() {
    const response = await fetch("http://127.0.0.1:8000/teachers")
    const teachers = await response.json()
    console.log(teachers)

    const container = document.getElementById("teachers")

    for (const teacher of teachers) {
        console.log(teacher)
        const teacherPara = document.createElement("p")
        teacherPara.textContent = `${teacher.first_name}`
        container.appendChild(teacherPara)
    }
}

loadTeachers()

async function loadSubjects() {
    const response = await fetch("http://127.0.0.1:8000/subjects")
    const subjects = await response.json()
    console.log(subjects)

    const container = document.getElementById("subjects")

    for (const subject of subjects) {
        console.log(subject)
        const subjectPara = document.createElement("p")
        subjectPara.textContent = `${subject.subject}`
        container.appendChild(subjectPara)
    }
}

loadSubjects()