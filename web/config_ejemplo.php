<?php
// Este es un ejemplo de configuración para login usando PDO
// NO contiene credenciales reales

$host = "localhost";
$db   = "database_name";
$user = "database_user";
$pass = "database_password";

$dsn = "mysql:host=$host;dbname=$db;charset=utf8mb4";

try {
    $pdo = new PDO($dsn, $user, $pass, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION
    ]);
} catch (PDOException $e) {
    die("Error de conexión PDO: " . $e->getMessage());
}