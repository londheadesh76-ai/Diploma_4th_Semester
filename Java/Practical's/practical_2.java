class practical_2 {
    public static void main(String[] args){
        int a =  5, b = 6;
        System.out.println("Adittion: " + (a+b));
        System.out.println("Substraction: " + (a-b));
        System.out.println("Multiplication: " +(a*b));
        System.out.println("Division: " + (a/b));
        if (a>b){
            System.out.println(a + " is Large than " + b);
        }
        else if(a<b){
            System.out.println(b + " is Large than " + a);
        }
        else if(a==b){
            System.out.println("Both are equal");
        }
    }
}
