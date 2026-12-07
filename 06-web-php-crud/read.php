<?php
// read.php - lista usuários (GET)
require 'db.php';

$stmt = $pdo->query('SELECT id, nome, email, data_criacao FROM usuarios ORDER BY id DESC');
$rows = $stmt->fetchAll();
echo json_encode($rows);
?>