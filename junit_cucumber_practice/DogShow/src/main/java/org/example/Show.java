package org.example;

public class Show {
    String location;
    String typeShow;

    public Show(String location, String typeShow) {
        this.location = location;
        this.typeShow = typeShow;
    }

    public static String determineAge(int numberOfMonths) {
        if (numberOfMonths < 3) {
            return "no participate";

        } else if (numberOfMonths >= 3 && numberOfMonths <= 6) {
            return "baby";
            
        } else if (numberOfMonths > 6 && numberOfMonths < 15) {
            return "young";

        } else if (numberOfMonths >= 15 && numberOfMonths < 24) {
            return "mature";

        } else {
            return "incorrect input";
        }
    }
}
