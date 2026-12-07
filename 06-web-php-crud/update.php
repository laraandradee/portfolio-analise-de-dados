<?php
// update.php - atualiza usuário (PUT)
require 'db.php';

$data = json_decode(file_get_contents('php://input'), true);
if (!$data || !isset($data['id'])) {
    http_response_code(400);
    echo json_encode(['error' => 'Dados inválidos']);
    exit;
}

$id = (int)$data['id'];
$nome = $data['nome'] ?? null;
$email = $data['email'] ?? null;
$senha = $data['senha'] ?? null;

$fields = [];
$params = [];

if ($nome !== null) { $fields[] = 'nome = ?'; $params[] = $nome; }
if ($email !== null) { $fields[] = 'email = ?'; $params[] = $email; }
if ($senha !== null) { $fields[] = 'senha = ?'; $params[] = password_hash($senha, PASSWORD_DEFAULT); }

if (empty($fields)) {
    http_response_code(400);
    echo json_encode(['error' => 'Nada para atualizar']);
    exit;
}

$params[] = $id;
$sql = 'UPDATE usuarios SET ' . implode(', ', $fields) . ' WHERE id = ?';
$stmt = $pdo->prepare($sql);
try {
    $stmt->execute($params);
    echo json_encode(['success' => true]);
} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode(['error' => $e->getMessage()]);
}
?>