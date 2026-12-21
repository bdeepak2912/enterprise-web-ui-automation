@checkout
Feature: Checkout
  Background:
    Given I am logged in as a standard user
    When I add product "Sauce Labs Backpack" to the cart
    And I open the shopping cart
    And I proceed to checkout
  Scenario: Complete checkout with valid details
    When I submit checkout details from Excel row 1
    And I finish checkout
    Then I should see the order confirmation
  Scenario Outline: Mandatory checkout fields
    When I submit checkout details "<first>", "<last>", "<postal>"
    Then I should see checkout error containing "<message>"
    Examples:
      | first  | last  | postal | message                  |
      |        | Kumar | 600001 | First Name is required   |
      | Deepak |       | 600001 | Last Name is required    |
      | Deepak | Kumar |        | Postal Code is required  |
  Scenario: Checkout summary
    When I submit checkout details from Excel row 1
    Then the checkout summary should contain "Sauce Labs Backpack" with matching subtotal
  Scenario: Successful order confirmation
    When I submit checkout details from Excel row 1
    And I finish checkout
    Then I should see the order confirmation
