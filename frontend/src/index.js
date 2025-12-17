// Minimal frontend entry for the Resume Builder dev server
function el(tag, text, cls) {
  const e = document.createElement(tag);
  if (text) e.textContent = text;
  if (cls) e.className = cls;
  return e;
}

const app = document.getElementById('app') || document.body;

const header = el('h1', 'Resume Builder — Dev Preview');
const status = el('div', 'Checking backend...', 'status');
const usersList = el('pre', '', 'users');

app.appendChild(header);
app.appendChild(status);
app.appendChild(usersList);

async function checkBackend() {
  try {
    const res = await fetch('http://127.0.0.1:8000/');
    const data = await res.json();
    status.textContent = 'Backend: ' + (data.message || JSON.stringify(data));
  } catch (err) {
    status.textContent = 'Backend not reachable (is uvicorn running?): ' + err.message;
  }
}

async function loadUsers() {
  try {
    const res = await fetch('http://127.0.0.1:8000/api/v1/users/');
    const data = await res.json();
    usersList.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    usersList.textContent = 'Could not load users: ' + err.message;
  }
}

checkBackend();
loadUsers();

// Hot reload friendly
if (module && module.hot) {
  module.hot.accept();
}
