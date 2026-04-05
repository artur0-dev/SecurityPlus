<?php
// Solo metodo POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(403);
    die("Prohibido");
}

// comprobar que viene de la web
if (empty($_SERVER['HTTP_REFERER']) || strpos($_SERVER['HTTP_REFERER'], 'pruebas1234.com') === false) {
    http_response_code(403);
    die("Prohibido");
}

// ===== Conexion a la base de datos =====
require_once "config.php";

// ===== Pillo datos enviados por POST =====
$nombre  = $_POST['nombre'] ?? '';
$email   = $_POST['email'] ?? '';
$mensaje = $_POST['mensaje'] ?? '';

// ===== Validacion en servidor =====
if (empty($nombre) || empty($email) || empty($mensaje)) {
    http_response_code(400); // Bad Request
    echo "Faltan datos obligatorios";
    exit;
}

// ===== Consulta=====
$stmt = $conn->prepare("INSERT INTO contacto (nombre, email, mensaje) VALUES (?, ?, ?)");
if (!$stmt) {
    http_response_code(500);
    die("Error en prepare(): " . $conn->error);
}
$stmt->bind_param("sss", $nombre, $email, $mensaje);

// ===== Ejecutar consulta =====
if ($stmt->execute()) {
    http_response_code(200); // 200 OK
    echo "OK";
} else {
    http_response_code(500); // Internal Server Error
    echo "Error al guardar el mensaje: " . $stmt->error;
}

$stmt->close();
$conn->close();
?>
