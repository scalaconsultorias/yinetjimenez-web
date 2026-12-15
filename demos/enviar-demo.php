<?php
// Recibe los formularios de las propuestas-demo (yinetjimenez.mx/demos/...) con archivos adjuntos
// y los manda por correo a contacto@scalaconsultorias.com. Copia de los datos en ../solicitudes-demos.csv (fuera de public_html).
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }

// Solo desde las demos de yinetjimenez.mx
$origen = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origen !== '' && !preg_match('#^https?://(www\.)?yinetjimenez\.(com|mx)(/|$)#i', $origen)) { http_response_code(403); echo '{"ok":false}'; exit; }
// Trampa para robots
if (!empty($_POST['sitio_web_confirmar'])) { echo '{"ok":true}'; exit; }

$limpio = function ($v, $max = 4000) {
  $v = (string)$v;
  return mb_substr(strip_tags(trim(str_replace(["\r\n", "\r"], "\n", $v))), 0, $max);
};
$demo = $limpio($_POST['_demo'] ?? 'demo', 80);
$titulo = $limpio($_POST['_titulo'] ?? 'Formulario de demo', 120);

$lineas = []; $fila = [date('c'), $demo]; $email = ''; $quien = '';
foreach ($_POST as $k => $v) {
  if ($k === '' || $k[0] === '_' || $k === 'sitio_web_confirmar' || is_array($v)) continue;
  $k = str_replace('_', ' ', $limpio($k, 80)); $v = $limpio($v);
  if ($v === '') continue;
  if (!$email && preg_match('/mail|correo/i', $k)) $email = filter_var($v, FILTER_VALIDATE_EMAIL) ?: '';
  if (!$quien && preg_match('/nombre comercial|empresa|negocio/i', $k)) $quien = $v;
  $lineas[] = $k . ': ' . $v; $fila[] = $k . '=' . $v;
}

// Adjuntos: hasta 8 archivos, 8 MB cada uno, 20 MB en total
$permitidos = ['pdf','jpg','jpeg','png','webp','heic','gif','doc','docx','xls','xlsx','csv','txt','zip'];
$adjuntos = []; $total = 0; $omitidos = [];
if (!empty($_FILES['archivos']) && is_array($_FILES['archivos']['name'])) {
  $n = count($_FILES['archivos']['name']);
  for ($i = 0; $i < $n && count($adjuntos) < 8; $i++) {
    if ($_FILES['archivos']['error'][$i] !== UPLOAD_ERR_OK) { if ($_FILES['archivos']['error'][$i] !== UPLOAD_ERR_NO_FILE) $omitidos[] = $_FILES['archivos']['name'][$i]; continue; }
    $nombre = preg_replace('/[^\w.\- ()áéíóúñÁÉÍÓÚÑ]/u', '_', basename($_FILES['archivos']['name'][$i]));
    $ext = strtolower(pathinfo($nombre, PATHINFO_EXTENSION));
    $tam = (int)$_FILES['archivos']['size'][$i];
    if (!in_array($ext, $permitidos, true) || $tam > 8 * 1024 * 1024 || $total + $tam > 20 * 1024 * 1024) { $omitidos[] = $nombre; continue; }
    $contenido = file_get_contents($_FILES['archivos']['tmp_name'][$i]);
    if ($contenido === false) { $omitidos[] = $nombre; continue; }
    $total += $tam;
    $adjuntos[] = [$nombre, $contenido];
  }
}

$asunto = 'Demo · ' . $titulo . ($quien !== '' ? ': ' . $quien : '');
$cuerpo = $asunto . "\n\n" . implode("\n", $lineas)
  . "\n\nArchivos adjuntos: " . (count($adjuntos) ? implode(', ', array_column($adjuntos, 0)) : 'ninguno')
  . (count($omitidos) ? "\nArchivos no adjuntados (formato o tamaño no permitido): " . implode(', ', $omitidos) : '')
  . "\n\nEnviado desde yinetjimenez.mx/demos/" . $demo . "/ el " . date('d/m/Y H:i') . ".\n";

$limite = 'scala_' . bin2hex(random_bytes(8));
$cab = "From: Demos Scala Consultorías <no-reply@yinetjimenez.com>\r\n" . ($email ? "Reply-To: " . $email . "\r\n" : '')
     . "MIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"" . $limite . "\"\r\n";
$msg = "--" . $limite . "\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
     . chunk_split(base64_encode($cuerpo)) . "\r\n";
foreach ($adjuntos as [$nombre, $contenido]) {
  $msg .= "--" . $limite . "\r\nContent-Type: application/octet-stream; name=\"=?UTF-8?B?" . base64_encode($nombre) . "?=\"\r\n"
        . "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"=?UTF-8?B?" . base64_encode($nombre) . "?=\"\r\n\r\n"
        . chunk_split(base64_encode($contenido)) . "\r\n";
}
$msg .= "--" . $limite . "--\r\n";

$enviado = @mail('contacto@scalaconsultorias.com', '=?UTF-8?B?' . base64_encode($asunto) . '?=', $msg, $cab, '-fno-reply@yinetjimenez.com');
$fila[] = 'adjuntos=' . implode('|', array_column($adjuntos, 0));
$guardado = false;
if ($fh = @fopen(dirname(__DIR__, 2) . '/solicitudes-demos.csv', 'a')) { $guardado = fputcsv($fh, $fila) !== false; fclose($fh); }
if (!$enviado) { http_response_code(500); echo json_encode(['ok' => false, 'guardado' => $guardado]); exit; }
echo json_encode(['ok' => true, 'adjuntos' => count($adjuntos), 'omitidos' => $omitidos]);
