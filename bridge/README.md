# JOBFERRY image approval bridge

This small PHP page uploads an image to `JOBFERRY/jobferry-automation` → `assets/` using the GitHub Contents API. It does **not** publish to Facebook or Instagram.

## Important limitation

ChatGPT cannot currently trigger this website upload just because someone types "Approve" in chat. Until a direct image-transfer integration is available, use this private page to upload the final approved image. This removes the need to open GitHub or upload files there manually.

## Install on jobferry.in hosting

1. Upload `upload.php` to a folder under `public_html`, for example `public_html/image-approval/upload.php`.
2. Create a private PHP config file OUTSIDE `public_html`, for example `/home/YOUR_CPANEL_USER/jobferry-bridge-config.php`. Do not put it in a public folder and do not commit it to GitHub.
3. Put this content in that private config file, replacing the placeholders:

```php
<?php
return [
  'repo_owner' => 'JOBFERRY',
  'repo_name' => 'jobferry-automation',
  'github_token' => 'YOUR_FINE_GRAINED_GITHUB_TOKEN',
  'upload_password_hash' => 'YOUR_PASSWORD_HASH'
];
```

4. Create a fine-grained GitHub personal access token for only `JOBFERRY/jobferry-automation`, with **Contents: Read and write**. No other permissions are needed. Store it only in the private config file. Never paste it into chat or commit it.
5. Generate a password hash on your hosting account with PHP: `php -r "echo password_hash('CHOOSE-A-LONG-UNIQUE-PASSWORD', PASSWORD_DEFAULT), PHP_EOL;"`. Put the resulting hash in `upload_password_hash`. Do not use the example password.
6. Ensure PHP cURL and Fileinfo extensions are enabled. Open `https://jobferry.in/image-approval/upload.php` (adjust the path if you chose another folder), sign in, choose the approved image, and press Save.
7. Confirm the new image appears in the repository's `assets/` folder. Then delete the temporary test image `assets/incoming/workflow-test.png.b64` if it is still present.

## Security

- Keep the config file outside `public_html`.
- Use HTTPS only and a long unique password.
- The repository is public, so uploaded image files in it are public.
- The upload page accepts PNG/JPG/WEBP up to 15 MB.
- Do not store GitHub tokens in this repository, in browser JavaScript, or in chat.
