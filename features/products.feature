@products
Feature: Product inventory
  Background:
    Given I am logged in as a standard user
  Scenario: Products are displayed
    Then products should be displayed
  Scenario: Product names and prices are valid
    Then product names and prices should be valid
  Scenario Outline: Product sorting
    When I sort products by "<option>"
    Then products should be sorted by "<option>"
    Examples:
      | option |
      | lohi   |
      | hilo   |
      | az     |
      | za     |
