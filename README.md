Build a backend solution that automatically checks whether digital media content is suitable for different frontend layouts. This will reduce manual checks, avoid UI issues, and save time for both backend and frontend teams.
You are required to create a Python/Django service that verifies content details before they are sent to the frontend.
Each layout has specific requirements, and the service should ensure only valid content is delivered to the UI.
What You Need to Do
Define rules for at least three layouts:
Hero
Carousel
Grid

For each layout, check required content details such as:
Title availability
Image or video presence
Content duration or size limits
If content does not meet layout rules, it should be excluded.
Arrange valid content in a meaningful order (for example, based on priority or view count).
Create one Django API that returns layout-ready content in JSON format.

Expected Outcome
Automated validation of content for frontend layouts
Reduced manual coordination between backend and frontend teams
Improved UI stability and content quality
