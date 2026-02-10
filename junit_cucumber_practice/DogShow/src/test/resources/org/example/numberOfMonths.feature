Feature: NumberOfMonths
  Scenario: Check young group
    Given Number of months is assigned
    When Calculate group
    Then Expect to receive group young