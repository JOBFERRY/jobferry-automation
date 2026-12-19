# Meta API setup for JOBFERRY

This repository includes a GitHub Actions workflow for publishing only individually approved JOBFERRY drafts.

## Account requirements
- You must control the JOBFERRY Facebook Page and have permission to create Page content.
- Instagram must be a Professional (Business or Creator) account linked to the Facebook Page.
- Meta may require App Review and Business Verification before production publishing.

## Required Meta permissions
Facebook Page publishing:
- pages_manage_posts
- pages_read_engagement
- pages_show_list

Instagram publishing (Facebook Login flow):
- instagram_basic
- instagram_content_publish
- pages_show_list
- pages_read_engagement

## GitHub Actions secrets
Open the repository's Settings -> Secrets and variables -> Actions -> New repository secret.

The publishing workflow requires all six secrets below:

- META_PAGE_ACCESS_TOKEN — Page access token with publishing permission.
- META_PAGE_ID — numeric Facebook Page ID.
- INSTAGRAM_ACCESS_TOKEN — access token authorised for Instagram publishing.
- INSTAGRAM_USER_ID — Instagram Professional account ID.
- SUPABASE_URL — Supabase project URL.
- SUPABASE_SERVICE_ROLE_KEY — Supabase service-role key.

Keep all tokens and keys private. Never paste them into chat, issues, source files, or commits.

The Supabase Storage bucket used by the workflow is named `jobferry-media`. The workflow uploads approved image files there and uses the resulting public image URL for Meta publishing. Ensure the bucket exists and that uploaded objects can be read publicly by Meta. Do not expose the service-role key.

## How publishing works
1. The daily-content workflow creates a draft issue with the image preview and caption.
2. Review the exact image and caption in the GitHub issue.
3. Add the `approved` label only when you want that exact post published.
4. The publishing workflow runs daily at 7:30 PM India time, or can be started manually from GitHub Actions.
5. It publishes to Instagram and Facebook separately, records each successful platform publication, and marks the issue `published` after both succeed.

A draft without the `approved` label is not published. Do not add the label to a post that has not been reviewed.

## Cost
The workflow uses GitHub Actions, Meta's publishing APIs, and Supabase Storage. Check the free-tier limits and current usage in each service. No OpenAI API key or paid content-generation service is required.

## Official references
- Facebook Page Feed: https://developers.facebook.com/docs/graph-api/reference/page/feed/
- Meta Instagram API: https://developers.facebook.com/docs/instagram-platform/
