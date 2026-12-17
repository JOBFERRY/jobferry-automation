<?php
declare(strict_types=1);
session_start();

/*
 * JOBFERRY image approval bridge.
 * Keep config.php OUTSIDE public_html. See README.md before installing.
 */
$configFile = dirname(__DIR__, 2) . '/jobferry-bridge-config.php';
if (!is_file($configFile)) {
    http_response_code(503);
    exit('Setup incomplete: private config file is missing.');
}
$config = require $configFile;

function h(string $value): string {
    return htmlspecialchars($value, ENT_QUOTES, 'UTF-8');
}

$message = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['logout'])) {
    $_SESSION = [];
    session_destroy();
    header('Location: ' . strtok($_SERVER['REQUEST_URI'], '?'));
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['password'])) {
    if (password_verify((string)$_POST['password'], (string)$config['upload_password_hash'])) {
        session_regenerate_id(true);
        $_SESSION['jobferry_bridge_ok'] = true;
    } else {
        $message = 'Password incorrect.';
    }
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['upload'])) {
    if (empty($_SESSION['jobferry_bridge_ok'])) {
        http_response_code(403);
        exit('Please sign in first.');
    }
    if (!isset($_FILES['image']) || $_FILES['image']['error'] !== UPLOAD_ERR_OK) {
        $message = 'Please choose an image file.';
    } elseif ($_FILES['image']['size'] > 15 * 1024 * 1024) {
        $message = 'Image must be 15 MB or smaller.';
    } else {
        $tmp = $_FILES['image']['tmp_name'];
        $finfo = new finfo(FILEINFO_MIME_TYPE);
        $mime = $finfo->file($tmp);
        $allowed = ['image/png' => 'png', 'image/jpeg' => 'jpg', 'image/webp' => 'webp'];
        if (!isset($allowed[$mime]) || @getimagesize($tmp) === false) {
            $message = 'Only valid PNG, JPG, or WEBP images are accepted.';
        } else {
            $bytes = file_get_contents($tmp);
            $filename = 'jobferry-' . date('Ymd-His') . '-' . bin2hex(random_bytes(3)) . '.' . $allowed[$mime];
            $apiUrl = 'https://api.github.com/repos/' . rawurlencode($config['repo_owner']) . '/' . rawurlencode($config['repo_name']) . '/contents/assets/' . $filename;
            $payload = json_encode([
                'message' => 'Add approved JOBFERRY image: ' . $filename,
                'content' => base64_encode($bytes),
                'branch' => 'main'
            ], JSON_UNESCAPED_SLASHES);

            $ch = curl_init($apiUrl);
            curl_setopt_array($ch, [
                CURLOPT_RETURNTRANSFER => true,
                CURLOPT_CUSTOMREQUEST => 'PUT',
                CURLOPT_POSTFIELDS => $payload,
                CURLOPT_HTTPHEADER => [
                    'Accept: application/vnd.github+json',
                    'Authorization: Bearer ' . $config['github_token'],
                    'X-GitHub-Api-Version: 2022-11-28',
                    'User-Agent: JOBFERRY-Image-Bridge',
                    'Content-Type: application/json'
                ],
                CURLOPT_TIMEOUT => 45
            ]);
            $response = curl_exec($ch);
            $status = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
            $curlError = curl_error($ch);
            curl_close($ch);

            if ($response !== false && $status >= 200 && $status < 300) {
                $result = json_decode($response, true);
                $url = $result['content']['html_url'] ?? '';
                $message = 'Image saved in JOBFERRY repository: ' . $filename . ($url ? ' — ' . $url : '');
            } else {
                error_log('JOBFERRY bridge GitHub error HTTP ' . $status . ': ' . ($curlError ?: (string)$response));
                $message = 'GitHub upload failed (HTTP ' . $status . '). Check server error log and token permissions.';
            }
        }
    }
}
?>
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JOBFERRY Image Approval</title>
<style>
body{font-family:Arial,sans-serif;background:#f3f7fc;color:#100b70;margin:0;padding:24px}
main{max-width:520px;margin:8vh auto;background:#fff;padding:28px;border-radius:16px;box-shadow:0 8px 30px #10205018}
h1{font-size:24px}p{line-height:1.5;color:#333}
input,button{box-sizing:border-box;width:100%;padding:13px;margin:10px 0;border-radius:8px;font-size:16px}
input{border:1px solid #ccd5e2}button{border:0;background:#20b5f2;color:#071044;font-weight:bold;cursor:pointer}
.notice{padding:12px;background:#eaf4ff;border-radius:8px;overflow-wrap:anywhere}
</style>
</head>
<body><main>
<h1>JOBFERRY Image Approval</h1>
<p>Upload the final image here. After you press Save, it will be added to the <b>assets</b> folder in the JOBFERRY GitHub repository. This does not publish anything to social media.</p>
<?php if ($message !== ''): ?><div class="notice"><?=h($message)?></div><?php endif; ?>
<?php if (empty($_SESSION['jobferry_bridge_ok'])): ?>
<form method="post">
<label for="password">Private upload password</label>
<input id="password" type="password" name="password" required autocomplete="current-password">
<button type="submit">Sign in</button>
</form>
<?php else: ?>
<form method="post" enctype="multipart/form-data">
<label for="image">Choose approved image (PNG, JPG, WEBP; max 15 MB)</label>
<input id="image" type="file" name="image" accept="image/png,image/jpeg,image/webp" required>
<button type="submit" name="upload" value="1">Save approved image to GitHub</button>
</form>
<form method="post"><button type="submit" name="logout" value="1">Sign out</button></form>
<?php endif; ?>
</main></body></html>
