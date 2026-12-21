@cart
Feature: Shopping cart
  Background:
    Given I am logged in as a standard user
  Scenario: Add one product
    When I add product "Sauce Labs Backpack" to the cart
    And I open the shopping cart
    Then the cart should contain "Sauce Labs Backpack"
  Scenario: Add multiple products
    When I add product "Sauce Labs Backpack" to the cart
    And I add product "Sauce Labs Bike Light" to the cart
    And I open the shopping cart
    Then the cart should contain 2 items
  Scenario: Remove product
    When I add product "Sauce Labs Backpack" to the cart
    And I open the shopping cart
    And I remove product "Sauce Labs Backpack" from the cart
    Then the cart should not contain "Sauce Labs Backpack"
  Scenario: Cart badge count
    When I add product "Sauce Labs Backpack" to the cart
    And I add product "Sauce Labs Bike Light" to the cart
    Then the cart badge should show 2
