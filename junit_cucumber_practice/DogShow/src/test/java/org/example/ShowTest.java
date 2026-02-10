package org.example;

import io.cucumber.java.en.Given;
import io.cucumber.java.en.Then;
import io.cucumber.java.en.When;
import junit.framework.Assert;

public class ShowTest {
    int numberOfMonths;
    String group;

    @Given("Number of months is assigned")
    public void settingNumberOfMonths() {
        this.numberOfMonths = 10;
    }

    @When("Calculate group")
    public void calculate() {
        this.group = Show.determineAge(numberOfMonths);
    }

    @Then("Expect to receive group young")
    public void checkingResult() {
        Assert.assertEquals("young", this.group);
    }
}
