package org.example;

public class Product {
    String name;
    Double price;

    public Product (String name, double price) {
        this.name = name;
        this.price = price;
    }

    public double calculatePriceWithTax(double tax) {
        double priceWithTax = this.price + this.price * (tax / 100);
        return priceWithTax;
    }
}
