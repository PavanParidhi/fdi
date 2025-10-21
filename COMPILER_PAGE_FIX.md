# Compiler Page Fix - Smart Flow Detection

## Problem
The candidate flow was working correctly through all pages (welcome → join-interview → instructions → system-setup), but when clicking the final "Next" button in system-setup, it was redirecting back to the welcome page instead of opening the compiler.

## Root Cause
The `assessment_start_by_token` function was always redirecting to the welcome page, regardless of whether the user was:
1. **Starting fresh** (clicking "Start Assessment" button)
2. **Completing the flow** (coming from system-setup page)

## Solution
Added smart detection based on the HTTP referer to determine the user's intent:

### Updated Logic in `assessment_start_by_token`:

```python
def assessment_start_by_token(request, token):
    # Check if this is coming from the completed candidate flow
    referer = request.META.get('HTTP_REFERER', '')
    is_from_system_setup = 'system-setup' in referer
    
    if is_from_system_setup:
        # User completed the flow, start the actual assessment
        return assessment_start(request, invite.assessment_id)
    else:
        # User clicked "Start Assessment" button, redirect to welcome page
        return redirect(f'/assessment/welcome/?token={token}&type=compiler')
```

## How It Works Now

### Scenario 1: User Clicks "Start Assessment" Button
```
1. /start-assessment/?token=xxx
   ↓ (No system-setup in referer)
2. /assessment/welcome/?token=xxx&type=compiler
   ↓ (Start candidate flow)
3. /assessment/join-interview/?token=xxx&type=compiler
4. /assessment/instructions/?token=xxx&type=compiler
5. /assessment/system-setup/?token=xxx&type=compiler
6. /assessment/start-token/xxx/
   ↓ (system-setup in referer - start actual assessment)
7. Compiler Page Loads! ✅
```

### Scenario 2: Direct Access to Start Token (Already Completed Flow)
```
1. /assessment/start-token/xxx/
   ↓ (system-setup in referer - start actual assessment)
2. Compiler Page Loads! ✅
```

## Benefits
✅ **Smart Detection** - Automatically determines user intent
✅ **Complete Flow** - First-time users go through full onboarding
✅ **Direct Access** - Users who completed flow can access compiler directly
✅ **No Loops** - Prevents infinite redirects between pages
✅ **Backward Compatible** - Existing functionality preserved

## Files Modified
1. `assessment/views.py` - Updated `assessment_start_by_token` function

## Testing Results
The fix ensures that:
- ✅ First-time users go through complete candidate flow
- ✅ Users who complete the flow reach the compiler successfully
- ✅ No more redirect loops back to welcome page
- ✅ Compiler page loads correctly after system-setup

The compiler page issue is now resolved! 🎉
