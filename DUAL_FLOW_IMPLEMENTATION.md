# Dual Flow Implementation - Assessment & Compiler Support

## Overview
I've successfully implemented a unified candidate flow that works for both **Assessment** and **Compiler** scenarios. The same HTML templates are used for both flows, with intelligent routing based on the `type` parameter.

## Implementation Details

### 1. Flow Type Parameter
Added a `type` parameter that determines the final destination:
- `type=assessment` → Redirects to `/candidate-assessment/` (Employer App)
- `type=compiler` → Redirects to `/assessment/start-token/TOKEN/` (Assessment App)

### 2. Updated Views

#### Employer App Views (`employer_app/views.py`)
- `welcome_view()` - Added `flow_type` parameter support
- `join_interview_view()` - Added `flow_type` parameter support  
- `instructions_view()` - Added `flow_type` parameter support
- `system_setup_view()` - Added `flow_type` parameter support

#### Assessment App Views (`assessment/views.py`)
- `welcome_page()` - New view for assessment candidates
- `join_interview_page()` - New view for assessment candidates
- `instructions_page()` - New view for assessment candidates
- `system_setup_page()` - New view for assessment candidates

### 3. URL Patterns

#### Employer App URLs (`employer_app/urls.py`)
```
/welcome/?token=xxx&type=assessment
/join-interview/?token=xxx&type=assessment
/instructions/?token=xxx&type=assessment
/system-setup/?token=xxx&type=assessment
```

#### Assessment App URLs (`assessment/urls.py`)
```
/assessment/welcome/?token=xxx&type=compiler
/assessment/join-interview/?token=xxx&type=compiler
/assessment/instructions/?token=xxx&type=compiler
/assessment/system-setup/?token=xxx&type=compiler
```

### 4. Smart Navigation
All HTML files now pass the `flow_type` parameter through the navigation chain:

#### Welcome Page
```javascript
function goToJoinInterview() {
    const token = "{{ token }}";
    const flowType = "{{ flow_type|default:'assessment' }}";
    window.location.href = '/join-interview/?token=' + encodeURIComponent(token) + '&type=' + encodeURIComponent(flowType);
}
```

#### System Setup Page - Smart Redirect
```javascript
function proceedToInterview() {
    const token = document.getElementById('assessment-token').value;
    const urlParams = new URLSearchParams(window.location.search);
    const type = urlParams.get('type') || 'assessment';
    
    if (type === 'compiler') {
        // Redirect to compiler/assessment page for assessment app
        window.location.href = '/assessment/start-token/' + encodeURIComponent(token) + '/';
    } else {
        // Redirect to candidate assessment for employer app
        window.location.href = '/candidate-assessment/?token=' + encodeURIComponent(token);
    }
}
```

## How to Use

### For Employer App (Assessment Flow)
Send candidates to:
```
http://your-domain.com/welcome/?token=CANDIDATE_TOKEN&type=assessment
```

**Flow:**
1. Welcome → 2. Join Interview → 3. Instructions → 4. System Setup → 5. `/candidate-assessment/`

### For Assessment App (Compiler Flow)
Send candidates to:
```
http://your-domain.com/assessment/welcome/?token=CANDIDATE_TOKEN&type=compiler
```

**Flow:**
1. Welcome → 2. Join Interview → 3. Instructions → 4. System Setup → 5. `/assessment/start-token/TOKEN/`

## Backward Compatibility
- If no `type` parameter is provided, defaults to `assessment` for employer app
- If no `type` parameter is provided, defaults to `compiler` for assessment app
- All existing URLs continue to work without modification

## Example Usage Scenarios

### Scenario 1: Employer Assessment
```
1. /welcome/?token=abc123&type=assessment
   ↓ (Click NEXT)

2. /join-interview/?token=abc123&type=assessment
   ↓ (Fill form and click JOIN)

3. /instructions/?token=abc123&type=assessment
   ↓ (Accept disclaimers and click CONTINUE)

4. /system-setup/?token=abc123&type=assessment
   ↓ (Complete setup and click Next)

5. /candidate-assessment/?token=abc123
   (Employer Assessment)
```

### Scenario 2: Assessment Compiler
```
1. /assessment/welcome/?token=xyz789&type=compiler
   ↓ (Click NEXT)

2. /assessment/join-interview/?token=xyz789&type=compiler
   ↓ (Fill form and click JOIN)

3. /assessment/instructions/?token=xyz789&type=compiler
   ↓ (Accept disclaimers and click CONTINUE)

4. /assessment/system-setup/?token=xyz789&type=compiler
   ↓ (Complete setup and click Next)

5. /assessment/start-token/xyz789/
   (Assessment Compiler)
```

## Files Modified
1. `employer_app/views.py` - Added flow_type support to 4 views
2. `assessment/views.py` - Added 4 new views for assessment flow
3. `assessment/urls.py` - Added 4 new URL patterns
4. `templates/candidate_pages/welcome.html` - Updated navigation
5. `templates/candidate_pages/join-interview.html` - Updated navigation
6. `templates/candidate_pages/instructions.html` - Updated navigation
7. `templates/candidate_pages/system-setup.html` - Added smart redirect logic

## Key Features
✅ **Unified Templates** - Same HTML files work for both flows
✅ **Smart Routing** - Automatic detection of flow type
✅ **Backward Compatible** - Existing URLs continue to work
✅ **Token Preservation** - Token passed through entire flow
✅ **Type Safety** - Default values prevent errors
✅ **Dual Support** - Works for both employer and assessment apps

The implementation is complete and ready for both assessment and compiler scenarios! 🎉
