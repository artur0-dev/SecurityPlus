<?php
session_start();
header('Content-Type: application/json');

// ----------------- CONEXIÓN BDD -----------------
require_once "config.php";

if ($conn->connect_error) {
    echo json_encode([
        'success' => false,
        'message' => 'Error de conexión a la base de datos: ' . $conn->connect_error
    ]);
    exit;
}

// ----------------- LECTURA JSON -----------------
$data = json_decode(file_get_contents('php://input'), true);

$action   = $data['action'] ?? '';
$username = trim($data['usuario'] ?? '');
$password = $data['password'] ?? '';
$email    = trim($data['email'] ?? '');

// ================= REGISTRO =================
if ($action === 'registrar') {

    if (!$username || !$password || !$email) {
        echo json_encode([
            'success' => false,
            'message' => 'Completa todos los campos'
        ]);
        exit;
    }

    //================= Comprobar si usuario o email ya existe =================
    $stmt = $conn->prepare("SELECT id FROM usuarios WHERE usuario=? OR email=?");
    $stmt->bind_param("ss", $username, $email);
    $stmt->execute();
    $result = $stmt->get_result();
    if ($result->fetch_assoc()) {
        echo json_encode([
            'success' => false,
            'message' => 'Usuario o email ya existe'
        ]);
        exit;
    }

    //================= Insertar nuevo usuario =================
    $hash = password_hash($password, PASSWORD_DEFAULT);
    $stmt = $conn->prepare("INSERT INTO usuarios(usuario,password,email) VALUES(?,?,?)");
    $stmt->bind_param("sss", $username, $hash, $email);
    $stmt->execute();

    echo json_encode([
        'success' => true,
        'message' => 'Registro correcto',
        'usuario' => $username,
        'email'   => $email
    ]);
    exit;
}

// ================= LOGIN =================
if ($action === 'login') {

    if (!$username || !$password) {
        echo json_encode([
            'success' => false,
            'message' => 'Completa todos los campos'
        ]);
        exit;
    }

    //================= Buscar por usuario o email =================
    $stmt = $conn->prepare("SELECT * FROM usuarios WHERE usuario=? OR email=?");
    $stmt->bind_param("ss", $username, $username);
    $stmt->execute();
    $result = $stmt->get_result();
    $userData = $result->fetch_assoc();

    if (!$userData || !password_verify($password, $userData['password'])) {
        echo json_encode([
            'success' => false,
            'message' => 'Usuario o contraseña incorrectos'
        ]);
        exit;
    }

    // Guardar sesión
    $_SESSION['usuario'] = $userData['usuario'];

    echo json_encode([
        'success' => true,
        'message' => 'Login correcto',
        'usuario' => $userData['usuario'],
        'email'   => $userData['email']
    ]);
    exit;
}

// ================= ACCIÓN NO VÁLIDA =================
echo json_encode([
    'success' => false,
    'message' => 'Acción no válida'
]);
exit;
?>
