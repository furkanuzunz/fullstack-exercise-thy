// API bağlantı adresi
const API_BASE = 'http://localhost:8000';

function resetStudentForm() {
    const studentForm = document.getElementById('student-form');
    const hiddenStudentIdInput = document.getElementById('student-id');

    if (studentForm) {
        studentForm.reset();
    }

    if (hiddenStudentIdInput) {
        hiddenStudentIdInput.value = '';
    }
}

function populateStudentForm(student) {
    const firstNameInput = document.getElementById('student-first-name');
    const lastNameInput = document.getElementById('student-last-name');
    const studentNumberInput = document.getElementById('student-number');
    const classSelect = document.getElementById('student-class-select');
    const hiddenStudentIdInput = document.getElementById('student-id');

    if (firstNameInput) {
        firstNameInput.value = student.first_name || '';
    }

    if (lastNameInput) {
        lastNameInput.value = student.last_name || '';
    }

    if (studentNumberInput) {
        studentNumberInput.value = student.student_number || '';
    }

    if (classSelect) {
        const classIdValue = student.class_id !== null && student.class_id !== undefined ? String(student.class_id) : '';
        classSelect.value = classIdValue;
    }

    if (hiddenStudentIdInput) {
        hiddenStudentIdInput.value = student.id;
    }
}

// Sınıfları API'den çek
async function loadClasses() {
    try {
        const response = await fetch(`${API_BASE}/api/classes`);
        if (!response.ok) {
            throw new Error('Sınıflar yüklenemedi.');
        }

        const data = await response.json();
        const select = document.getElementById('student-class-select');
        const classList = document.getElementById('class-list');

        if (select) {
            select.innerHTML = '<option value="">Sınıf seçiniz</option>';
            data.forEach((classItem) => {
                const option = document.createElement('option');
                option.value = classItem.id;
                option.textContent = classItem.name;
                select.appendChild(option);
            });
        }

        if (classList) {
            classList.innerHTML = `
                <ul>
                    ${data.map((classItem) => `
                        <li>
                            <span>${classItem.name}</span>
                            <button type="button" class="delete-class-btn" data-class-id="${classItem.id}" data-class-name="${classItem.name}">Sil</button>
                        </li>
                    `).join('')}
                </ul>
            `;

            const deleteButtons = classList.querySelectorAll('button.delete-class-btn');
            deleteButtons.forEach((button) => {
                button.addEventListener('click', async () => {
                    if (button.disabled) {
                        return;
                    }

                    const classId = Number(button.dataset.classId);
                    const className = button.dataset.className || 'Bu sınıf';
                    const confirmed = confirm(`${className} sınıfını silmek istiyor musunuz?`);

                    if (!confirmed) {
                        return;
                    }

                    button.disabled = true;

                    try {
                        const deleteResponse = await fetch(`${API_BASE}/api/classes/${classId}`, {
                            method: 'DELETE',
                        });

                        if (!deleteResponse.ok) {
                            const errorData = await deleteResponse.json().catch(() => ({}));
                            alert(errorData.detail || 'Sınıf silinemedi.');
                            return;
                        }

                        await loadClasses();
                    } catch (error) {
                        console.error('Sınıf silinemedi:', error);
                        alert('Bağlantı hatası nedeniyle sınıf silinemedi.');
                    } finally {
                        button.disabled = false;
                    }
                });
            });
        }

        return data;
    } catch (error) {
        console.error('Sınıflar yüklenemedi:', error);
        alert('Sınıflar yüklenemedi.');
        return [];
    }
}

// Öğrencileri API'den çek
async function loadStudents() {
    try {
        const response = await fetch(`${API_BASE}/api/students`);
        if (!response.ok) {
            throw new Error('Öğrenciler yüklenemedi.');
        }

        const data = await response.json();
        const studentsTableBody = document.getElementById('students-table-body');

        if (studentsTableBody) {
            studentsTableBody.innerHTML = '';
            data.forEach((student) => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${student.first_name}</td>
                    <td>${student.last_name}</td>
                    <td>${student.student_number}</td>
                    <td>${student.class_id !== null ? student.class_id : 'Atanmamış'}</td>
                    <td>
                        <button type="button" data-action="edit" data-student-id="${student.id}">Edit</button>
                        <button type="button" data-action="delete" data-student-id="${student.id}">Delete</button>
                    </td>
                `;

                const editButton = row.querySelector('button[data-action="edit"]');
                const deleteButton = row.querySelector('button[data-action="delete"]');

                if (editButton) {
                    editButton.addEventListener('click', () => {
                        populateStudentForm(student);
                    });
                }

                if (deleteButton) {
                    deleteButton.addEventListener('click', async () => {
                        if (deleteButton.disabled) return;

                        const confirmed = confirm(`${student.first_name} ${student.last_name} adlı öğrenciyi silmek istiyor musunuz?`);
                        if (!confirmed) {
                            return;
                        }

                        deleteButton.disabled = true;

                        try {
                            const deleteResponse = await fetch(`${API_BASE}/api/students/${student.id}`, {
                                method: 'DELETE',
                            });

                            if (!deleteResponse.ok) {
                                const errorData = await deleteResponse.json().catch(() => ({}));
                                alert(`Hata ${deleteResponse.status}: ${errorData.detail || 'Öğrenci silinemedi.'}`);
                                return;
                            }

                            await loadStudents();
                        } catch (error) {
                            console.error('Öğrenci silinemedi:', error);
                            alert('Bağlantı hatası nedeniyle öğrenci silinemedi.');
                        } finally {
                            deleteButton.disabled = false;
                        }
                    });
                }

                studentsTableBody.appendChild(row);
            });
        }
    } catch (error) {
        console.error('Öğrenciler yüklenemedi:', error);
        alert('Öğrenciler yüklenemedi.');
    }
}

// Sayfa açıldığında veri çek
window.addEventListener('DOMContentLoaded', () => {
    const classForm = document.getElementById('class-form');
    const studentForm = document.getElementById('student-form');

    if (classForm) {
        classForm.addEventListener('submit', async (event) => {
            event.preventDefault();

            const classNameInput = document.getElementById('class-name');
            const className = classNameInput ? classNameInput.value.trim() : '';

            if (!className) {
                return;
            }

            try {
                const response = await fetch(`${API_BASE}/api/classes`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ name: className }),
                });

                if (response.ok) {
                    if (classNameInput) {
                        classNameInput.value = '';
                    }
                    loadClasses();
                } else {
                    const errorData = await response.json().catch(() => ({}));
                    alert(errorData.detail || 'Sınıf eklenemedi.');
                }
            } catch (error) {
                console.error('Sınıf eklenemedi:', error);
                alert('Bağlantı hatası nedeniyle sınıf eklenemedi.');
            }
        });
    }

    if (studentForm) {
        studentForm.addEventListener('submit', async (event) => {
            event.preventDefault();

            const firstNameInput = document.getElementById('student-first-name');
            const lastNameInput = document.getElementById('student-last-name');
            const studentNumberInput = document.getElementById('student-number');
            const classSelect = document.getElementById('student-class-select');
            const hiddenStudentIdInput = document.getElementById('student-id');

            const firstName = firstNameInput ? firstNameInput.value.trim() : '';
            const lastName = lastNameInput ? lastNameInput.value.trim() : '';
            const studentNumber = studentNumberInput ? studentNumberInput.value.trim() : '';
            const classIdValue = classSelect ? classSelect.value : '';
            const classId = classIdValue === '' ? null : Number(classIdValue);
            const studentId = hiddenStudentIdInput ? hiddenStudentIdInput.value.trim() : '';

            if (!firstName || !lastName || !studentNumber) {
                return;
            }

            try {
                const response = await fetch(
                    studentId ? `${API_BASE}/api/students/${studentId}` : `${API_BASE}/api/students`,
                    {
                        method: studentId ? 'PUT' : 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({
                            first_name: firstName,
                            last_name: lastName,
                            student_number: studentNumber,
                            class_id: classId,
                        }),
                    }
                );

                if (response.ok) {
                    resetStudentForm();
                    loadStudents();
                } else {
                    const errorData = await response.json().catch(() => ({}));
                    alert(errorData.detail || (studentId ? 'Öğrenci güncellenemedi.' : 'Öğrenci eklenemedi.'));
                }
            } catch (error) {
                console.error('Öğrenci kaydetme hatası:', error);
                alert('Bağlantı hatası nedeniyle öğrenci kaydedilemedi.');
            }
        });
    }

    loadClasses();
    loadStudents();
});
