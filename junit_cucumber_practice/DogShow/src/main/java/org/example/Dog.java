package org.example;

public class Dog {
    private String name;
    String breed;
    int numberOfMonths;

    public Dog (String name, String breed, int numberOfMonths) {
        this.name = name;
        this.breed = breed;
        this.numberOfMonths = numberOfMonths;
    }

    public String getName() {
        return this.name;
    }

    public void setName(String assignedName) {
        this.name = assignedName;
    }
}
