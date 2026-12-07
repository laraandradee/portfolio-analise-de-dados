<?php
// delete.php - apaga usuário (DELETE)
require 'db.php';

$data = json_decode(file_get_contents('php://input'), true);
if (!$data || !isset($data['id'])) {
    http_response_code(400);
    echo json_encode(['error' => 'Dados inválidos']);
    exit;
}

$id = (int)$data['id'];
$stmt = $pdo->prepare('DELETE FROM usuarios WHERE id = ?');
try {
    $stmt->execute([$id]);
    echo json_encode(['success' => true]);
} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode(['error' => $e->getMessage()]);
}
?>