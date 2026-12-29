
# Example: AD-synced groups referenced in Labs 01-03
# Groups are mastered in AD, not created in Okta.
data "okta_group" "sso" {
  name = "SG-Okta-SSO-Required"
}
data "okta_group" "mfa" {
  name = "SG-Okta-MFA-Required"
}
