package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;
import static mn.edu.must.sqat.GumballMachine.State.*;

class GumballMachineTest {

    private void check(GumballMachine m, GumballMachine.State state,
                       int remaining, int dispensed) {
        assertEquals(state, m.getState());
        assertEquals(remaining, m.getGumballs());
        assertEquals(dispensed, m.getDispensed());
    }

    @Test
    void initialIdle() {
        GumballMachine m = new GumballMachine(3);
        check(m, IDLE, 3, 0);
        assertFalse(m.hasCoin());
    }

    @Test
    void initialSoldOut() {
        GumballMachine m = new GumballMachine(0);
        check(m, SOLD_OUT, 0, 0);
        assertFalse(m.hasCoin());
    }

    @Test
    void idleInsertCoin() {
        GumballMachine m = new GumballMachine(3);
        assertTrue(m.insertCoin());
        check(m, READY, 3, 0);
    }

    @Test
    void idleEjectCoin() {
        GumballMachine m = new GumballMachine(3);
        assertFalse(m.ejectCoin());
        check(m, IDLE, 3, 0);
    }

    @Test
    void idleTurnCrank() {
        GumballMachine m = new GumballMachine(3);
        assertFalse(m.turnCrank());
        check(m, IDLE, 3, 0);
    }

    @Test
    void idleRefill() {
        GumballMachine m = new GumballMachine(3);
        assertTrue(m.refill(2));
        check(m, IDLE, 5, 0);
    }

    @Test
    void readyInsertCoin() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();

        assertFalse(m.insertCoin());
        check(m, READY, 3, 0);
    }

    @Test
    void readyEjectCoin() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();

        assertTrue(m.ejectCoin());
        check(m, IDLE, 3, 0);
    }

    @Test
    void readyTurnCrankWithStock() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();

        assertTrue(m.turnCrank());
        check(m, IDLE, 2, 1);
    }

    @Test
    void readyTurnCrankLastGumball() {
        GumballMachine m = new GumballMachine(1);
        m.insertCoin();

        assertTrue(m.turnCrank());
        check(m, SOLD_OUT, 0, 1);
    }

    @Test
    void readyRefill() {
        GumballMachine m = new GumballMachine(3);
        m.insertCoin();

        assertTrue(m.refill(2));
        check(m, READY, 5, 0);
    }

    @Test
    void soldOutInsertCoin() {
        GumballMachine m = new GumballMachine(0);
        assertFalse(m.insertCoin());
        check(m, SOLD_OUT, 0, 0);
    }

    @Test
    void soldOutEjectCoin() {
        GumballMachine m = new GumballMachine(0);
        assertFalse(m.ejectCoin());
        check(m, SOLD_OUT, 0, 0);
    }

    @Test
    void soldOutTurnCrank() {
        GumballMachine m = new GumballMachine(0);
        assertFalse(m.turnCrank());
        check(m, SOLD_OUT, 0, 0);
    }

    @Test
    void soldOutRefill() {
        GumballMachine m = new GumballMachine(0);
        assertTrue(m.refill(2));
        check(m, IDLE, 2, 0);
    }

    @Test
    void invalidRefillDoesNotChangeState() {
        GumballMachine idle = new GumballMachine(3);
        GumballMachine ready = new GumballMachine(3);
        GumballMachine soldOut = new GumballMachine(0);
        ready.insertCoin();

        for (int n : new int[]{0, -1}) {
            assertFalse(idle.refill(n));
            assertFalse(ready.refill(n));
            assertFalse(soldOut.refill(n));

            check(idle, IDLE, 3, 0);
            check(ready, READY, 3, 0);
            check(soldOut, SOLD_OUT, 0, 0);

            assertFalse(idle.hasCoin());
            assertTrue(ready.hasCoin());
            assertFalse(soldOut.hasCoin());
        }
    }

    @Test
    void lastGumballClearsCoin() {
        GumballMachine m = new GumballMachine(1);

        assertTrue(m.insertCoin());
        assertTrue(m.turnCrank());

        check(m, SOLD_OUT, 0, 1);
        assertFalse(m.hasCoin(), "Coin must be cleared after dispensing");
    }
}
