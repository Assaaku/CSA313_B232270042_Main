package mn.edu.must.sqat;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class ScholarshipCalculatorTest {

    ScholarshipCalculator calc;

    @BeforeEach
    void setUp() {
        calc = new ScholarshipCalculator();
    }

    @Test
    void letterGrade_returnsCorrectGradeForAllRanges() {
        assertEquals("A", calc.letterGrade(95));
        assertEquals("B", calc.letterGrade(85));
        assertEquals("C", calc.letterGrade(75));
        assertEquals("D", calc.letterGrade(65));
        assertEquals("F", calc.letterGrade(30));
    }

    @Test
    void letterGrade_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.letterGrade(-1));

        assertThrows(IllegalArgumentException.class,
                () -> calc.letterGrade(101));
    }

    @Test
    void gpa_returnsCorrectAverage() {
        assertEquals(3.5, calc.gpa(new double[]{95, 85}), 0.000001);
        assertEquals(1.5, calc.gpa(new double[]{75, 65}), 0.000001);
        assertEquals(0.0, calc.gpa(new double[]{40}), 0.000001);
    }

    @Test
    void gpa_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.gpa(null));

        assertThrows(IllegalArgumentException.class,
                () -> calc.gpa(new double[]{}));
    }

    @Test
    void scholarship_returnsCorrectPercentage() {
        assertEquals(100, calc.scholarship(3.9, 16, false));
        assertEquals(70, calc.scholarship(3.5, 13, false));
        assertEquals(50, calc.scholarship(3.1, 5, false));
        assertEquals(0, calc.scholarship(2.0, 1, false));
        assertEquals(0, calc.scholarship(4.0, 20, true));
    }

    @Test
    void scholarship_invalidInputs_throw() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(4.1, 10, false));

        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(3.0, -1, false));
    }

    @Test
    void letterGrade_gradeBoundaries() {
        assertEquals("A", calc.letterGrade(90));
        assertEquals("B", calc.letterGrade(89.99));
        assertEquals("B", calc.letterGrade(80));
        assertEquals("C", calc.letterGrade(79.99));
        assertEquals("C", calc.letterGrade(70));
        assertEquals("D", calc.letterGrade(69.99));
        assertEquals("D", calc.letterGrade(60));
        assertEquals("F", calc.letterGrade(59.99));
    }

    @Test
    void letterGrade_validInputLimits() {
        assertEquals("F", calc.letterGrade(0));
        assertEquals("A", calc.letterGrade(100));
    }

    @Test
    void letterGrade_justOutsideInputLimits() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.letterGrade(-0.01));

        assertThrows(IllegalArgumentException.class,
                () -> calc.letterGrade(100.01));
    }

    @Test
    void gpa_eachGradeHasCorrectPointValue() {
        assertEquals(4.0, calc.gpa(new double[]{95}), 0.000001);
        assertEquals(3.0, calc.gpa(new double[]{85}), 0.000001);
        assertEquals(2.0, calc.gpa(new double[]{75}), 0.000001);
        assertEquals(1.0, calc.gpa(new double[]{65}), 0.000001);
        assertEquals(0.0, calc.gpa(new double[]{55}), 0.000001);
    }

    @Test
    void gpa_mixedGradesUseCorrectAverage() {
        assertEquals(2.0,
                calc.gpa(new double[]{95, 85, 75, 65, 55}),
                0.000001);

        assertEquals(3.5,
                calc.gpa(new double[]{95, 95, 75, 95}),
                0.000001);

        assertEquals(2.5,
                calc.gpa(new double[]{95, 85, 75, 65}),
                0.000001);
    }

    @Test
    void gpa_gradeBoundaries() {
        assertEquals(2.0,
                calc.gpa(new double[]{90, 80, 70, 60, 0}),
                0.000001);
    }

    @Test
    void gpa_invalidScoreInsideArrayThrows() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.gpa(new double[]{95, -1}));

        assertThrows(IllegalArgumentException.class,
                () -> calc.gpa(new double[]{85, 101}));
    }

    @Test
    void scholarship_hundredPercentBoundary() {
        assertEquals(100, calc.scholarship(3.8, 15, false));
        assertEquals(70, calc.scholarship(3.7999, 15, false));
        assertEquals(70, calc.scholarship(3.8, 14, false));
        assertEquals(100, calc.scholarship(3.8, 16, false));
    }

    @Test
    void scholarship_seventyPercentBoundary() {
        assertEquals(70, calc.scholarship(3.4, 12, false));
        assertEquals(50, calc.scholarship(3.3999, 12, false));
        assertEquals(50, calc.scholarship(3.4, 11, false));
        assertEquals(70, calc.scholarship(3.4, 13, false));
    }

    @Test
    void scholarship_fiftyPercentBoundary() {
        assertEquals(50, calc.scholarship(3.0, 0, false));
        assertEquals(50, calc.scholarship(3.0001, 0, false));
        assertEquals(0, calc.scholarship(2.9999, 0, false));
    }

    @Test
    void scholarship_validInputLimits() {
        assertEquals(0, calc.scholarship(0.0, 0, false));
        assertEquals(0, calc.scholarship(0.0, 20, false));
        assertEquals(50, calc.scholarship(4.0, 0, false));
        assertEquals(70, calc.scholarship(4.0, 12, false));
        assertEquals(100, calc.scholarship(4.0, 15, false));
    }

    @Test
    void scholarship_invalidInputLimits() {
        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(-0.0001, 15, false));

        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(4.0001, 15, false));

        assertThrows(IllegalArgumentException.class,
                () -> calc.scholarship(3.8, -1, false));
    }

    @Test
    void scholarship_violationOverridesAllAwards() {
        assertEquals(0, calc.scholarship(4.0, 20, true));
        assertEquals(0, calc.scholarship(3.8, 15, true));
        assertEquals(0, calc.scholarship(3.4, 12, true));
        assertEquals(0, calc.scholarship(3.0, 0, true));
    }
}
