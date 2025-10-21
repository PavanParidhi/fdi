# PAN Card Verification Fix

## Problem Identified
The PAN card verification in the system-setup page was only validating the **format** of the PAN number (using regex patterns) but was **not validating against the invited candidate's actual PAN number** from the database.

### Issue Details:
- **Email verification**: ✅ Working correctly - validates against invited candidate's email
- **PAN verification**: ❌ Only checking format, not database match
- **Result**: Any valid PAN format (like `EJKPB3979N`) would show as "correct" even if the invited candidate's PAN was different (like `BVOPV5927M`)

## Root Cause
The `captureIdProofImage()` function in `templates/candidate_pages/system-setup.html` was only performing format validation:

```javascript
// Before fix - only format validation
const isValid = (selectedIdType === 'pan' && validationPatterns.pan.test(extractedClean));
if (isValid) {
    // Shows success for ANY valid PAN format
    showMessage(idPictureMessageEl, "PAN captured successfully!", 'success');
}
```

## Solution Implemented

### Modified `captureIdProofImage()` Function
Added database verification for PAN cards specifically:

```javascript
if (isValid) {
    // If it's a PAN card, verify against the invited candidate's PAN
    if (selectedIdType === 'pan') {
        try {
            const token = document.getElementById('assessment-token').value;
            if (token) {
                showMessage(idPictureMessageEl, "Verifying PAN number against invitation...", 'info');
                
                const verificationResult = await verifyPanCard(token, extractedClean);
                
                if (verificationResult.success) {
                    idProofCaptured = true;
                    identificationNumber.value = extracted;
                    showMessage(idPictureMessageEl, `PAN card captured and verified successfully!`, 'success');
                    captureIdProofBtn.disabled = true;
                    recaptureIdProofBtn.disabled = false;
                } else {
                    idProofCaptured = false;
                    identificationNumber.value = '';
                    showMessage(idPictureMessageEl, verificationResult.message, 'error');
                    recaptureIdProofBtn.disabled = false;
                    captureIdProofBtn.disabled = true;
                    return;
                }
            }
        } catch (verificationError) {
            // Handle verification errors
        }
    } else {
        // For non-PAN IDs, just proceed with format validation
    }
}
```

## How It Works Now

### 1. **Format Validation First**
- Extracts PAN number from captured image using LLM
- Validates PAN format using regex: `/^[A-Z]{5}[0-9]{4}[A-Z]{1}$/`

### 2. **Database Verification for PAN Cards**
- If format is valid AND it's a PAN card:
  - Calls `verifyPanCard(token, panNumber)` API
  - Compares against invited candidate's PAN in database
  - Shows success only if PAN matches the invitation

### 3. **User Experience**
- **Correct PAN**: "PAN card captured and verified successfully!"
- **Wrong PAN**: "PAN number does not match the invited candidate. Expected: [correct PAN]"
- **Invalid Format**: "The captured number does not match the expected format for a PAN"

## Testing Scenarios

### ✅ **Scenario 1: Correct PAN**
- **Invited PAN**: `BVOPV5927M`
- **Captured PAN**: `BVOPV5927M`
- **Result**: ✅ Success - "PAN card captured and verified successfully!"

### ❌ **Scenario 2: Wrong PAN (Your Issue)**
- **Invited PAN**: `BVOPV5927M`
- **Captured PAN**: `EJKPB3979N`
- **Result**: ❌ Error - "PAN number does not match the invited candidate. Expected: BVOPV5927M"

### ❌ **Scenario 3: Invalid PAN Format**
- **Captured PAN**: `INVALID123`
- **Result**: ❌ Error - "The captured number does not match the expected format for a PAN"

## API Integration
The fix uses the existing `verifyPanCard()` function which calls:
- **Assessment App**: `/assessment/api/verify-pan/`
- **Employer App**: `/api/verify-pan/`

Both APIs validate against their respective database models:
- `CodingCandidateInvite` (assessment app)
- `CandidateInvite` (employer app)

## Files Modified
1. **`templates/candidate_pages/system-setup.html`** - Enhanced `captureIdProofImage()` function

## Benefits
- ✅ **Security**: Only invited candidates with correct PAN can proceed
- ✅ **User Experience**: Clear error messages with expected PAN number
- ✅ **Consistency**: PAN verification now matches email verification behavior
- ✅ **Backward Compatibility**: Non-PAN ID types still work with format validation only

The PAN card verification now properly validates against the database, ensuring only the invited candidate can proceed with the assessment! 🎉
