<?php
// Recibe los formularios de scalaconsultorias.com (reenviados por su función de Cloudflare)
// y los manda a contacto@scalaconsultorias.com. Copia en ../solicitudes-scala.csv (fuera de public_html).
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
$clave = $_SERVER['HTTP_X_SCALA_CLAVE'] ?? '';
if (!hash_equals('a69b9ab707d4f4ae7b4e6c61fd1873aaf84c05d49f0f17e8c67d832928683711', hash('sha256', $clave))) { http_response_code(403); echo '{"ok":false}'; exit; }
$d = json_decode(file_get_contents('php://input', false, null, 0, 200000), true);
if (!is_array($d)) { http_response_code(400); echo '{"ok":false}'; exit; }
$limpio = function ($v, $max = 20000) {
  $v = is_array($v) ? json_encode($v, JSON_UNESCAPED_UNICODE) : (string)$v;
  return mb_substr(strip_tags(trim(str_replace(["\r\n", "\r"], "\n", $v))), 0, $max);
};
$form = $limpio($d['form-name'] ?? 'formulario', 60);
$titulos = ['plan-clinica' => 'Plan de pacientes (calculadora para clínicas)', 'calculadora-precios' => 'Calculadora de precios',
  'contrato-influencers' => 'Contrato con influencers', 'elegibilidad' => 'Diagnóstico ¿califico?', 'ficha-inicio' => 'Ficha de inicio de cliente'];
$lineas = []; $fila = [date('c'), $form]; $email = '';
foreach ($d as $k => $v) {
  if ($k === 'form-name') continue;
  $v = $limpio($v);
  if ($v === '') continue;
  if (!$email && preg_match('/mail|correo/i', $k)) $email = filter_var($v, FILTER_VALIDATE_EMAIL) ?: '';
  $lineas[] = $k . ': ' . $v; $fila[] = $k . '=' . $v;
}
$quien = $limpio(($d['nombre'] ?? '') . ' ' . ($d['negocio'] ?? ($d['empresa'] ?? '')), 120);
$asunto = 'Scala · ' . ($titulos[$form] ?? $form) . (trim($quien) !== '' ? ': ' . trim($quien) : '');
$cuerpo = $asunto . "\n\n" . implode("\n", $lineas) . "\n\nEnviado desde scalaconsultorias.com el " . date('d/m/Y H:i') . ".\n";
$cab = "From: Web Scala Consultorías <no-reply@yinetjimenez.com>\r\n" . ($email ? "Reply-To: " . $email . "\r\n" : '')
     . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
$enviado = @mail('contacto@scalaconsultorias.com', '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cab, '-fno-reply@yinetjimenez.com');
$guardado = false;
if ($fh = @fopen(dirname(__DIR__) . '/solicitudes-scala.csv', 'a')) { $guardado = fputcsv($fh, $fila) !== false; fclose($fh); }
if (!$enviado && !$guardado) { http_response_code(500); echo '{"ok":false}'; exit; }
echo json_encode(['ok' => true, 'correo' => (bool)$enviado]);
