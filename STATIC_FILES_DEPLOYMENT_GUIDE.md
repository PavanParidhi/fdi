# Static Files Deployment Guide for ASGI/Daphne

## Problem
When using Daphne (ASGI server) instead of Django's development server, static files (CSS, JS, images) are not automatically served, resulting in 404 errors.

## Solution
We've implemented WhiteNoise middleware to handle static file serving in ASGI deployments.

## Changes Made

### 1. Updated `employer_project/settings.py`
- Added `whitenoise.middleware.WhiteNoiseMiddleware` to MIDDLEWARE
- Added `STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'`

### 2. Updated `employer_project/urls.py`
- Added `staticfiles_urlpatterns()` for static file serving
- This ensures static files are served in both DEBUG and production modes

### 3. Updated `requirements.txt`
- Added `whitenoise==6.6.0` dependency

## Deployment Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Step 3: Run with Daphne
```bash
daphne -b 0.0.0.0 -p 8000 employer_project.asgi:application
```

## Verification

### Test Static Files
Run the test script to verify static files are accessible:
```bash
python test_static_files.py
```

### Manual Testing
1. Open browser to `http://localhost:8000`
2. Navigate to the Question_Coding.html page
3. Check browser developer tools (F12) → Console
4. Verify no 404 errors for CSS/JS files

## Expected Results
- ✅ CSS files load correctly (Question_Style.css)
- ✅ JavaScript files load correctly (Question_Script.js)
- ✅ No 404 errors in browser console
- ✅ Page styling and functionality work as expected

## Troubleshooting

### If static files still don't load:
1. Check that `collectstatic` was run successfully
2. Verify WhiteNoise middleware is in the correct position (after SecurityMiddleware)
3. Check that `STATIC_ROOT` directory exists and contains files
4. Verify the static files are in the correct location

### Check static files location:
```bash
ls -la staticfiles/
ls -la staticfiles/css/
ls -la staticfiles/js/
```

### Alternative: Use Django's development server for testing
```bash
python manage.py runserver 0.0.0.0:8000
```

## Production Considerations
- WhiteNoise is suitable for small to medium deployments
- For high-traffic sites, consider using a CDN or reverse proxy (nginx) for static files
- Ensure `STATIC_ROOT` is properly configured for your deployment environment
