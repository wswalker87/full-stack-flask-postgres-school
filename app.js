async function loadStudents() {
    const response = await fetch("http://127.0.0.1:5000/students")
    const students = await response.json()
    console.log(students)

    const container = document.getElementById("students")

    // iterate through each student in array 
    for (const  student in students) {
        const p = document.createElement("p")
        p.innerText = `${student.first_name}`
        container.appendChild(p)
    }
}

loadStudents()