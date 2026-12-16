# JOBFERRY Automation

A free-first starter for JOBFERRY's daily social content workflow.

## Current stage
- GitHub repository and scheduled daily task are configured.
- The scheduled workflow opens a GitHub Issue every day at 09:00 India time (Asia/Kolkata).
- The issue reminds the team to prepare one post and follow the approved JOBFERRY brand and content rules.
- This workflow does **not** generate images or publish to social platforms yet.

## Approval and publishing safety
No social post is published by this repository. Publishing must remain disabled until the owner has configured and tested the official platform APIs and approved a specific post.

## What is still needed for direct publishing
1. Meta developer app and approved permissions for the Facebook Page and Instagram professional account.
2. LinkedIn developer app access and the required organization posting permission.
3. Secure GitHub Actions secrets for the relevant access tokens and account/page IDs.
4. A tested image-generation and image-hosting handoff. A ChatGPT subscription does not include OpenAI API credits; API usage, if chosen, is separate.

Never put passwords, access tokens, app secrets, or private keys in source files or GitHub Issues. Store secrets only in GitHub repository Actions secrets.

## Daily schedule
09:00 Asia/Kolkata (03:30 UTC), plus manual runs from the Actions tab.
