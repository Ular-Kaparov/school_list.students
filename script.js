function updateDateTime() {
    const date = new Date();
    
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    const formattedDate = date.toLocaleDateString('ru-RU', options);
    
    const formattedTime = date.toLocaleTimeString('ru-RU');

    document.getElementById('current-date').textContent = `Текущая дата: ${formattedDate}`;
    document.getElementById('current-time').textContent = `Текущее время: ${formattedTime}`;
}

function calculateAttendance() {
    const checkboxes = document.querySelectorAll('.attendance-checkbox');
    let presentCount = 0;
    let absentCount = 0;

    checkboxes.forEach(checkbox => {
        if (checkbox.checked) {
            presentCount++;
        } else {
            absentCount++;
        }
    });

    const summary = `Присутствуют: ${presentCount} учеников, отсутствуют: ${absentCount} учеников.`;
    document.getElementById('attendance-summary').textContent = summary;
}

function addStudent() {
    const studentNameInput = document.getElementById('student-name');
    const studentName = studentNameInput.value.trim();

    if (studentName) {
        const tbody = document.querySelector('#attendance-table tbody');
        const newRow = document.createElement('tr');
        newRow.innerHTML = `
            <td>${studentName}</td>
            <td><input type="checkbox" class="attendance-checkbox"></td>
            <td><button class="remove-btn">Удалить</button></td>
        `;
        
        tbody.appendChild(newRow);
        
        studentNameInput.value = '';
    }
}

function removeStudent(event) {
    if (event.target.classList.contains('remove-btn')) {
        const row = event.target.closest('tr');
        row.remove();
    }
}

setInterval(updateDateTime, 1000);

document.getElementById('calculate-attendance').addEventListener('click', calculateAttendance);
document.getElementById('add-student-btn').addEventListener('click', addStudent);
document.querySelector('#attendance-table tbody').addEventListener('click', removeStudent);

updateDateTime();
