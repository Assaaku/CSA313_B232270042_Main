package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;
import java.util.Arrays;

import static org.junit.jupiter.api.Assertions.*;
import static mn.edu.must.sqat.GumballMachine.State.*;

class ExplorerTest {

    enum Event {
        insertCoin, ejectCoin, turnCrank, refill2
    }

    private int checked;
    private int violations;
    private String first;

    private void apply(GumballMachine m, Event event) {
        switch (event) {
            case insertCoin -> m.insertCoin();
            case ejectCoin -> m.ejectCoin();
            case turnCrank -> m.turnCrank();
            case refill2 -> m.refill(2);
        }
    }

    private void explore(int initial, Event[] sequence, int position) {
        if (position < sequence.length) {
            for (Event event : Event.values()) {
                sequence[position] = event;
                explore(initial, sequence, position + 1);
            }
            return;
        }

        GumballMachine m = new GumballMachine(initial);

        for (Event event : sequence) {
            apply(m, event);
        }

        checked++;

        String broken = "";

        if (m.getGumballs() < 0)
            broken += "I1 ";

        if ((m.getState() == SOLD_OUT) != (m.getGumballs() == 0))
            broken += "I2 ";

        if (m.hasCoin() != (m.getState() == READY))
            broken += "I3 ";

        if (!broken.isEmpty()) {
            violations++;

            if (first == null) {
                first = "initial=" + initial
                        + ", sequence=" + Arrays.toString(sequence)
                        + ", violated=" + broken.trim()
                        + ", state=" + m.getState()
                        + ", hasCoin=" + m.hasCoin();
            }
        }
    }

    @Test
    void checkAllSequences() {
        for (int depth = 0; depth <= 5; depth++) {
            for (int initial : new int[]{0, 1, 3}) {
                explore(initial, new Event[depth], 0);
            }
        }

        System.out.println("checked=" + checked);
        System.out.println("violations=" + violations);
        System.out.println("counterexample=" + first);

        assertEquals(4095, checked);
        assertEquals(0, violations, "Invariant violations found");
    }
}
