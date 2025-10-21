# Navigation URL Fix - Dynamic URL Prefix Detection

## Problem
When clicking "NEXT" from the welcome page in the assessment app, it was trying to navigate to `/join-interview/` (employer app URL) instead of `/assessment/join-interview/` (assessment app URL), causing a 404 error.

## Root Cause
The same HTML templates were being used for both employer app and assessment app, but the navigation URLs were hardcoded to use the employer app URL pattern (`/join-interview/`, `/instructions/`, `/system-setup/`).

## Solution
Added dynamic URL prefix detection in JavaScript to determine which app is serving the page and use the appropriate URL pattern.

### Updated Navigation Logic

#### Before (Hardcoded URLs):
```javascript
// Always used employer app URLs
window.location.href = '/join-interview/?token=' + encodeURIComponent(token);
```

#### After (Dynamic URL Detection):
```javascript
// Determine the correct URL prefix based on current location
const currentPath = window.location.pathname;
let urlPrefix = '';

if (currentPath.includes('/assessment/')) {
    // We're in the assessment app
    urlPrefix = '/assessment/';
} else {
    // We're in the employer app
    urlPrefix = '/';
}

window.location.href = urlPrefix + 'join-interview/?token=' + encodeURIComponent(token);
```

## Files Updated

### 1. `templates/candidate_pages/welcome.html`
- Added dynamic URL prefix detection for join-interview navigation

### 2. `templates/candidate_pages/join-interview.html`
- Added dynamic URL prefix detection for instructions navigation

### 3. `templates/candidate_pages/instructions.html`
- Added dynamic URL prefix detection for system-setup navigation

## How It Works

### For Assessment App Flow:
```
1. /assessment/welcome/?token=xxx&type=compiler
   ↓ (Detects /assessment/ in URL, uses /assessment/ prefix)
2. /assessment/join-interview/?token=xxx&type=compiler
   ↓ (Detects /assessment/ in URL, uses /assessment/ prefix)
3. /assessment/instructions/?token=xxx&type=compiler
   ↓ (Detects /assessment/ in URL, uses /assessment/ prefix)
4. /assessment/system-setup/?token=xxx&type=compiler
   ↓ (Redirects to compiler)
5. /assessment/start-token/xxx/
```

### For Employer App Flow:
```
1. /welcome/?token=xxx&type=assessment
   ↓ (No /assessment/ in URL, uses / prefix)
2. /join-interview/?token=xxx&type=assessment
   ↓ (No /assessment/ in URL, uses / prefix)
3. /instructions/?token=xxx&type=assessment
   ↓ (No /assessment/ in URL, uses / prefix)
4. /system-setup/?token=xxx&type=assessment
   ↓ (Redirects to assessment)
5. /candidate-assessment/?token=xxx
```

## Benefits
✅ **Unified Templates** - Same HTML files work for both apps
✅ **Dynamic Navigation** - URLs automatically adjust based on current app
✅ **No Hardcoding** - No need to maintain separate templates
✅ **Backward Compatible** - Existing employer app flow continues to work
✅ **Error Prevention** - Eliminates 404 errors from wrong URL patterns

## Testing
The fix ensures that:
- Assessment app flow uses `/assessment/` prefixed URLs
- Employer app flow uses root-level URLs
- Navigation works correctly in both scenarios
- No 404 errors occur during the flow

The navigation issue is now resolved! 🎉
