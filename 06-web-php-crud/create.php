<?php
// create.php - cria novo usuário (POST)
require 'db.php';

$data = json_decode(file_get_contents('php://input'), true);
if (!$data || !isset($data['nome']) || !isset($data['email']) || !isset($data['senha'])) {
    http_response_code(400);
    echo json_encode(['error' => 'Dados inválidos']);
    exit;
}

$nome = $data['nome'];
$email = $data['email'];
$senha = password_hash($data['senha'], PASSWORD_DEFAULT);

$stmt = $pdo->prepare('INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)');
try {
    $stmt->execute([$nome, $email, $senha]);
    echo json_encode(['success' => true, 'id' => $pdo->lastInsertId()]);
} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode(['error' => $e->getMessage()]);
}
?>