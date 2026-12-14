// Minimal vanilla JS client for the SMS API. No build step.
const state = { token: sessionStorage.getItem("sms_token") };

const $ = (id) => document.getElementById(id);

function show(view) {
  $("login-view").hidden = view !== "login";
  $("students-view").hidden = view !== "students";
}

async function api(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (state.token) headers.Authorization = `Bearer ${state.token}`;
  const resp = await fetch(path, { ...options, headers });
  if (resp.status === 401) { logout(); throw new Error("Session expired"); }
  if (!resp.ok) {
    const body = await resp.json().catch(() => ({}));
    throw new Error(`${resp.status} ${body.detail || resp.statusText}` +
      (body.request_id ? ` (request ${body.request_id})` : ""));
  }
  return resp.status === 204 ? null : resp.json();
}

async function loadStudents() {
  $("list-error").hidden = true;
  try {
    const students = await api("/students");
    $("students-body").innerHTML = students.map((s) => `
      <tr>
        <td>${escapeHtml(s.first_name)} ${escapeHtml(s.last_name)}</td>
        <td>${escapeHtml(s.email)}</td>
        <td>${s.grade}</td>
        <td>${s.attendance_pct}%</td>
      </tr>`).join("");
  } catch (err) {
    $("list-error").textContent = `Could not load students: ${err.message}`;
    $("list-error").hidden = false;
  }
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

function logout() {
  state.token = null;
  sessionStorage.removeItem("sms_token");
  show("login");
}

$("login-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  $("login-error").hidden = true;
  try {
    const data = await api("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email: $("email").value, password: $("password").value }),
    });
    state.token = data.access_token;
    sessionStorage.setItem("sms_token", state.token);
    show("students");
    loadStudents();
  } catch (err) {
    $("login-error").textContent = err.message;
    $("login-error").hidden = false;
  }
});

$("refresh").addEventListener("click", loadStudents);
$("logout").addEventListener("click", logout);

if (state.token) { show("students"); loadStudents(); } else { show("login"); }
