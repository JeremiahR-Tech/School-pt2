package homework3;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.BeforeEach;


class GetChocTest {
    private vendingMachine vendingMachine;
    @BeforeEach
    void Init(){
        vendingMachine = new vendingMachine();
        vendingMachine.addChoc("c1");
        vendingMachine.addChoc("c2");
        vendingMachine.addChoc("c3");
        vendingMachine.addChoc("c1");
    }
    @Test void CheckGetExistingChoc() {
        StringBuffer choc = new StringBuffer ("xx");
        choc.replace (0, choc.length(), "c1");  
        vendingMachine.coin(100);
        assertEquals(10, vendingMachine.getChoc(choc));
    }
    @Test void CheckChocOutOfStock() {
        StringBuffer choc = new StringBuffer ("xx");
        choc.replace (0, choc.length(), "c4");  
        vendingMachine.coin(100);
        assertEquals(100, vendingMachine.getChoc(choc));
        assertEquals("", choc.toString());
    }
    @Test void CheckInsufficientFunds() {
        StringBuffer choc = new StringBuffer ("xx");
        choc.replace (0, choc.length(), "c1");  
        vendingMachine.coin(10);
        assertEquals(10, vendingMachine.getChoc(choc));
        assertEquals("", choc.toString());
    }

}
