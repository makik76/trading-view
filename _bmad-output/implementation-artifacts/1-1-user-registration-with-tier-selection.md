# Story 1.1: User Registration with Tier Selection

Status: in-progress

## Story

As a new user,
I want to register an account with my email and select a subscription tier,
so that I can access the platform features appropriate for my needs.

## Acceptance Criteria

1. **Given** I am on the registration page
    **When** I enter a valid email, strong password, and select a 'FREE' tier
    **Then** A new User record is created with 'FREE' tier and 'email_verified=False'
    **And** I receive a 201 Created response with my user profile data
    **And** The system validates that the email is unique

2. **Given** I try to register with an existing email
    **When** I submit the form
    **Then** I receive a 400 Bad Request error indicating the user already exists

## Tasks / Subtasks

- [x] Task 1: Setup User and Profile Models
  - [ ] Create Custom User model inheriting from `AbstractUser`
  - [ ] Add `tier` field (choices: FREE, PRO, ELITE)
  - [ ] Add `email_verified` boolean field
  - [ ] Run migrations and verify table structure
- [ ] Task 2: Implement Registration Serializer
  - [ ] Create `UserRegistrationSerializer`
  - [ ] Validate email uniqueness
  - [ ] Validate password strength (Django defaults)
  - [ ] Handle tier selection (default to FREE if missing)
- [ ] Task 3: Implement Registration View and URL
  - [ ] Create `RegisterView` (generics.CreateAPIView)
  - [ ] Allow `AllowAny` permission
  - [ ] Map URL to `/api/v1/auth/register/`
- [ ] Task 4: Unit Tests
  - [ ] Test successful registration (201)
  - [ ] Test duplicate email registration (400)
  - [ ] Test invalid password (400)
  - [ ] Verify database state after registration

## Dev Notes

### Architecture & Tech Stack

- **Framework:** Django 4.2+ with DRF 3.14+
- **Database:** PostgreSQL 15+
- **Auth Model:** Use Custom User Model (`accounts` app recommended)
- **Security:** Passwords must be hashed (argon2 or pbkdf2 - Django Default)

### Project Structure

- App Location: `backend/apps/accounts/` (Create if missing)
- API Versioning: `/api/v1/` prefix
- Serializers: `backend/apps/accounts/serializers.py`
- Views: `backend/apps/accounts/views.py`

### References

- [Epics Source](file:///c:/Users/Dullu%20Computers/Desktop/tradingview/_bmad-output/planning-artifacts/epics.md#L97)
- [Architecture Auth](file:///c:/Users/Dullu%20Computers/Desktop/tradingview/_bmad-output/planning-artifacts/architecture.md)

## Dev Agent Record

### Agent Model Used

Gemini 2.0 Flash Experimental

### Completion Notes List

- Initial story creation.
