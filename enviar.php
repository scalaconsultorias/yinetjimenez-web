<?php
// Recibe los formularios de yinetjimenez.com y los manda a contacto@scalaconsultorias.com.
// Además guarda una copia en ../solicitudes-web.csv (fuera de public_html) por si el correo falla.
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
$raw = file_get_contents('php://input', false, null, 0, 20000);
$d = json_decode($raw, true);
if (!is_array($d)) { http_response_code(400); echo '{"ok":false}'; exit; }
// trampa para robots: campo oculto que una persona no llena
if (!empty($d['web'])) { echo '{"ok":true}'; exit; }
$limpio = function ($v, $max = 2000) {
  $v = is_array($v) ? implode(', ', $v) : (string)$v;
  $v = trim(str_replace(["\r\n", "\r"], "\n", $v));
  return mb_substr(strip_tags($v), 0, $max);
};
$tipo = $limpio($d['tipo'] ?? 'diagnostico', 30);
$email = filter_var($limpio($d['email'] ?? '', 200), FILTER_VALIDATE_EMAIL);
if (!$email) { http_response_code(422); echo '{"ok":false,"error":"correo"}'; exit; }
$nombres = [
  'nombre' => 'Nombre', 'apellidos' => 'Apellidos', 'empresa' => 'Empresa', 'email' => 'Correo', 'telefono' => 'Teléfono',
  'pais' => 'País', 'rubro' => 'A qué se dedica', 'facturacion' => 'Facturación mensual', 'equipo_ventas' => 'Personas que venden',
  'resolver' => 'Quiere resolver', 'cuando' => 'Cuándo empezar', 'reto' => 'Qué intentó y no funcionó', 'etapa' => 'Etapa',
  'clinica' => 'Clínica o consultorio', 'whatsapp' => 'WhatsApp', 'origen' => 'Palabra clave (Google Ads)', 'pagina' => 'Página', 'utm' => 'Campaña'
];
$lineas = []; $fila = [date('c'), $tipo];
foreach ($nombres as $k => $t) {
  $v = $limpio($d[$k] ?? '');
  $fila[] = $v;
  if ($v !== '') $lineas[] = $t . ': ' . $v;
}
foreach ($d as $k => $v) { // cualquier campo nuevo que no esté en la lista
  if (!isset($nombres[$k]) && !in_array($k, ['tipo', 'web'], true)) { $v = $limpio($v); if ($v !== '') { $lineas[] = $k . ': ' . $v; $fila[] = $k . '=' . $v; } }
}
$quien = $limpio(($d['nombre'] ?? '') . ' ' . ($d['empresa'] ?? ($d['clinica'] ?? '')), 120);
$titulos = ['diagnostico' => 'Nueva solicitud de diagnóstico', 'newsletter' => 'Nueva suscripción al newsletter', 'guia' => 'Nueva descarga de la guía', 'regalo-crm' => 'Pedido del regalo de Navidad (CRM Clínica)', 'regalo-crm-belleza' => 'Pedido del regalo de Navidad (CRM Belleza)', 'regalo-crm-negocios' => 'Pedido del regalo de Navidad (CRM Negocios)'];
$asunto = ($titulos[$tipo] ?? 'Nuevo formulario de la web') . ($quien !== '' ? ': ' . $quien : '');
$cuerpo = $asunto . "\n\n" . implode("\n", $lineas) . "\n\nEnviado desde yinetjimenez.com el " . date('d/m/Y H:i') . ".\n";
$cab = "From: Web Yinet Jiménez <no-reply@yinetjimenez.com>\r\n"
     . "Reply-To: " . $email . "\r\n"
     . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
$enviado = @mail('contacto@scalaconsultorias.com', '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cab, '-fno-reply@yinetjimenez.com');
$guardado = false;
$csv = dirname(__DIR__) . '/solicitudes-web.csv';
if ($fh = @fopen($csv, 'a')) { $guardado = fputcsv($fh, $fila) !== false; fclose($fh); }
if (!$enviado && !$guardado) { http_response_code(500); echo '{"ok":false}'; exit; }
echo json_encode(['ok' => true, 'correo' => (bool)$enviado]);
