# Meta API setup for JOBFERRY

This repository is being prepared for official Meta publishing APIs. Publishing is intentionally NOT enabled yet.

## Before starting
- You must control the JOBFERRY Facebook Page and have the Page task needed to create content.
- Instagram must be a Professional account (Business or Creator).
- For the Facebook Login Instagram API flow, link the Instagram Professional account to the Facebook Page.
- Never paste passwords, app secrets, or access tokens into chat, source files, README files, or GitHub Issues.

## Meta app
1. Open https://developers.facebook.com/ and sign in with the Facebook account that manages the JOBFERRY Page.
2. Create a Meta app for the business use case that supports Facebook Login and the required Pages/Instagram APIs.
3. Add the Facebook Login and Instagram Graph API / Instagram API products as applicable in the current Meta dashboard.
4. Configure the app's privacy policy URL and any required app settings before requesting access.
5. For production use beyond app roles/testers, request the required permissions and complete Meta App Review / Business Verification if Meta requires it.

## Permissions for Facebook Page publishing
The official Page Feed publishing documentation lists:
- pages_manage_posts
- pages_read_engagement
- pages_show_list
The user requesting the Page token must have the Page task that permits content creation (CREATE_CONTENT or appropriate Page management access).

## Permissions for Instagram publishing (Facebook Login flow)
The Meta Instagram API documentation lists the relevant permissions:
- instagram_basic
- instagram_content_publish
- pages_show_list
- pages_read_engagement

The linked Instagram account must be a Professional account. Image publishing requires the media to be publicly accessible to Meta when the publish request is made. Complete Page Publishing Authorization if Meta requires it.

## GitHub Actions secrets (add only after Meta app setup)
Repository Settings -> Secrets and variables -> Actions -> New repository secret.

Expected secret names (values are never stored in the repository):
- META_PAGE_ACCESS_TOKEN
- META_PAGE_ID
- META_IG_USER_ID

Keep app secret and token values private. Do not put them in workflow YAML or commit them to Git.

## Publishing safety
No live publishing workflow is included yet. Before enabling it:
1. Validate the token and Page/account IDs using read-only API calls.
2. Test a draft/media container flow without publishing where supported.
3. Add an explicit owner approval gate for each post.
4. Only publish the exact approved image and caption.
5. Log the returned platform post IDs and failures.

## Official references
- Facebook Page Feed: https://developers.facebook.com/docs/graph-api/reference/page/feed/
- Meta Instagram API collection: https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api

## Cost note
Meta's API access does not itself mean all other services are free. GitHub Actions has usage limits. ChatGPT subscription does not include OpenAI API credits; do not add an OpenAI API key or paid service without explicit approval.
