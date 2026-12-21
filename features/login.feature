@login
Feature: SauceDemo login
  Scenario: Valid login
    Given I am on the login page
    When I log in as "standard"
    Then I should see the products page

  Scenario: Invalid login
    Given I am on the login page
    When I log in with username "unknown_user" and password "wrong_password"
    Then I should see login error containing "Username and password do not match"

  Scenario: Empty username and password
    Given I am on the login page
    When I log in with username "" and password ""
    Then I should see login error containing "Username is required"

  Scenario Outline: Login validation messages
    Given I am on the login page
    When I log in with username "<username>" and password "<password>"
    Then I should see login error containing "<message>"
    Examples:
      | username      | password     | message                            |
      |               | secret_sauce | Username is required               |
      | standard_user |              | Password is required               |
      | unknown_user  | bad          | Username and password do not match |
