# Assessment Scheduling Implementation

## Overview
This implementation adds scheduled time functionality to the invite candidates system. When scheduled times are provided, assessments are only available during that specific time window. Without scheduled times, assessments default to a 7-day availability period.

## Features Implemented

### 1. Backend Changes (views.py)

#### `add_candidate` function
- Enhanced datetime parsing with timezone support
- Stores scheduled start_time and end_time in CandidateInvite model
- Handles both ISO format and other datetime formats
- Converts times to UTC for consistent storage

#### `start_assessment` function  
- Added time validation before allowing assessment access
- Checks if current time is within the scheduled window
- Returns appropriate error messages for early/late access attempts
- Redirects to assessment_unavailable.html when outside schedule

#### `candidate_assessment` function
- Similar time validation as start_assessment
- Ensures consistent behavior across all assessment entry points

#### `send_invite_email` function
- Uses scheduled times from database if available
- Falls back to 7-day default period if no scheduled times
- Includes proper timezone handling in email content

### 2. Frontend Template (assessment_unavailable.html)
- User-friendly error page for scheduled assessments
- Shows appropriate messages for "not yet started" vs "expired" scenarios
- Auto-refresh functionality for pending assessments
- Contact information for support

### 3. Time Validation Logic

#### When Scheduled Times Are Set:
- `current_time < start_time`: Shows "Assessment not yet available" message
- `current_time > end_time`: Shows "Assessment window expired" message  
- `start_time <= current_time <= end_time`: Assessment is accessible

#### When No Scheduled Times:
- Assessment is immediately available for 7 days from invitation
- Standard email template with 7-day availability message

### 4. Database Integration
The CandidateInvite model already supports:
- `start_time`: DateTime field for assessment start
- `end_time`: DateTime field for assessment end  
- `time_zone`: String field for timezone information

### 5. Email Templates
- Dynamic content based on scheduled vs default availability
- Proper time formatting for user readability
- Timezone-aware display (IST format)

## Usage Flow

### Scheduled Assessment:
1. Employer sets start and end times on invite page
2. Times are stored in database with candidate invitation
3. Email sent with specific availability window
4. Assessment only accessible during scheduled window
5. Outside window shows unavailable message

### Default Assessment:
1. Employer doesn't set scheduled times
2. System defaults to 7-day availability  
3. Assessment immediately accessible for 7 days
4. Standard availability messaging in email

## Error Handling
- Invalid datetime formats are handled gracefully
- Missing timezone defaults to Asia/Kolkata
- Database errors don't break the invitation process
- User-friendly error messages for all scenarios

## Testing
- Server starts without errors (✓)
- Django system check passes (✓)
- All URL patterns configured correctly (✓)
- Frontend JavaScript handles scheduled times (✓)

## Files Modified
1. `employer_app/views.py` - Main logic implementation
2. `templates/automatic_pages/assessment_unavailable.html` - New template
3. Frontend already supported scheduled times

The implementation is now complete and ready for testing. The system will properly enforce scheduled time windows when provided, and default to 7-day availability otherwise.
