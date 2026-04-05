document.addEventListener('DOMContentLoaded', function(){

// ================== Comp Login ==================

const loginForm = document.getElementById('loginForm');
const emailid = document.getElementById('emailid');
const LoginRegisterBtn = document.getElementById('LoginBtnRegister');
//Volver al login
const LoginBtn = document.getElementById('LoginBtnLogin');

let isRegistering = false;

// Mostrar registro
if(LoginRegisterBtn){
LoginRegisterBtn.addEventListener('click', () => {

    isRegistering = true;

    emailid.style.display = "block";
    LoginRegisterBtn.style.display = "none";
    LoginBtn.style.display = "inline";

    loginForm.querySelector('[data-action="login"]').textContent = "Registrarse";
});
}

// Volver login
if(LoginBtn){
LoginBtn.addEventListener('click', () => {

    isRegistering = false;

    emailid.style.display = "none";
    LoginRegisterBtn.style.display = "inline";
    LoginBtn.style.display = "none";

    loginForm.querySelector('[data-action="login"]').textContent = "Iniciar Sesión";
});
}


// Menu movil

const menuToggle = document.getElementById("menuMovil");
const navLinks = document.getElementById("navLinks");

menuToggle.addEventListener("click", () => {
    navLinks.classList.toggle("active");
});

// Enviar formulario Registro/Login
if(loginForm){
loginForm.addEventListener('submit', function(e){

    e.preventDefault();

    const usuario = document.getElementById('usuario').value.trim();
    const password = document.getElementById('password').value.trim();
    const email = document.getElementById('emailid').value.trim();

    const action = isRegistering ? 'register' : 'login';

    console.log("Enviando:", action);

    fetch('login.php', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({
            usuario,
            password,
            email,
            action
        })
    })
    .then(r => r.json())
    .then(data => {

        alert(data.message);

        if(data.success){

            localStorage.setItem('loggedUser', JSON.stringify({
                usuario: data.usuario,
                email: data.email
            }));

            closeLogin();
            LoginBtnUserPanel();
        }

    })
    .catch(err => {
        console.error(err);
        alert("Error servidor"+err);
    });

});
}

// ================== PANEL LOGIN ==================

function openLogin(){
    document.getElementById('panel-login').classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeLogin(){
    document.getElementById('panel-login').classList.remove('active');
    document.body.style.overflow = 'auto';
}

// Hacer globales
window.openLogin = openLogin;
window.closeLogin = closeLogin;

// ================== PANEL USUARIO ==================

function LoginBtnUserPanel(){

    const user = JSON.parse(localStorage.getItem('loggedUser'));
    if(!user) return;

    document.getElementById('userName').textContent =
        `Usuario: ${user.usuario}`;

    document.getElementById('userEmail').textContent =
        `Email: ${user.email}`;

    document.getElementById('loginButton').style.display = 'none';
    document.getElementById('userPanel').style.display = 'block';
}

window.LoginBtnUserPanel = LoginBtnUserPanel;


LoginBtnUserPanel();

// Logout
const logoutBtn = document.getElementById('logoutBtn');

if(logoutBtn){
logoutBtn.addEventListener('click', () => {

    localStorage.removeItem('loggedUser');

    document.getElementById('userPanel').style.display = 'none';
    document.getElementById('loginButton').style.display = 'inline';

});
}

// ================== Form CONTACTO ==================

const form = document.getElementById('contactForm');

if(form){
form.addEventListener('submit', function(e){

    e.preventDefault();

    const formData = new FormData(form);

    fetch('contacto.php', {
        method: 'POST',
        body: formData
    })
    .then(res => res.text())
    .then(() => form.reset())
    .catch(err => console.error(err));
});
}


});