const API = 'http://localhost:5000/api';

async function loadPatients() {
  const res = await fetch(API + '/patients');
  const patients = await res.json();
  const tbody = document.getElementById('table-body');
  tbody.innerHTML = patients.map(p => '<tr><td>' + p.full_name + '</td><td>' + p.dob + '</td><td>' + p.email + '</td><td>' + p.glucose + '</td><td>' + p.haemoglobin + '</td><td>' + p.cholesterol + '</td><td class=remarks>' + (p.remarks || '-') + '</td><td><button class=btn-edit onclick=editPatient(' + p.id + ')>Edit</button><button class=btn-delete onclick=deletePatient(' + p.id + ')>Delete</button></td></tr>').join('');
}

function openModal(title) {
  document.getElementById('modal-title').textContent = title || 'Add Patient';
  document.getElementById('modal-overlay').classList.remove('hidden');
  document.getElementById('error-box').classList.add('hidden');
}

function closeModal() {
  document.getElementById('modal-overlay').classList.add('hidden');
  ['patient-id','f-name','f-dob','f-email','f-glucose','f-hb','f-chol'].forEach(function(id){
    document.getElementById(id).value = '';
  });
}

async function editPatient(id) {
  const res = await fetch(API + '/patients/' + id);
  const p = await res.json();
  document.getElementById('patient-id').value = p.id;
  document.getElementById('f-name').value = p.full_name;
  document.getElementById('f-dob').value = p.dob;
  document.getElementById('f-email').value = p.email;
  document.getElementById('f-glucose').value = p.glucose;
  document.getElementById('f-hb').value = p.haemoglobin;
  document.getElementById('f-chol').value = p.cholesterol;
  openModal('Edit Patient');
}

async function savePatient() {
  const id = document.getElementById('patient-id').value;
  const body = {
    full_name: document.getElementById('f-name').value,
    dob: document.getElementById('f-dob').value,
    email: document.getElementById('f-email').value,
    glucose: document.getElementById('f-glucose').value,
    haemoglobin: document.getElementById('f-hb').value,
    cholesterol: document.getElementById('f-chol').value
  };
  const btn = document.getElementById('btn-save');
  btn.textContent = 'Predicting...';
  btn.disabled = true;
  const url = id ? API + '/patients/' + id : API + '/patients';
  const method = id ? 'PUT' : 'POST';
  const res = await fetch(url, { method: method, headers: {'Content-Type':'application/json'}, body: JSON.stringify(body) });
  const data = await res.json();
  btn.textContent = 'Save and Predict';
  btn.disabled = false;
  if (!res.ok) {
    const box = document.getElementById('error-box');
    box.innerHTML = data.errors.join('<br>');
    box.classList.remove('hidden');
    return;
  }
  closeModal();
  loadPatients();
}

async function deletePatient(id) {
  if (!confirm('Delete this patient record?')) return;
  await fetch(API + '/patients/' + id, { method: 'DELETE' });
  loadPatients();
}

loadPatients();