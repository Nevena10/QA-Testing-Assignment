package org.example;

import org.junit.Assert;
import org.junit.Test;

public class ProductTest {

    @Test

    public void priceWithTaxTest() {
        Product product = new Product("Mouse", 100);
        double expected = 120;
        double actual = product.calculatePriceWithTax(20);

        Assert.assertEquals(expected, actual, 0);
    }
}
