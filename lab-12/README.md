# Лаборатори 12 — Загварт суурилсан тест ба model checker

**Оюутан:** Батбилэг Тэмүүлэн  
**Код:** B232270042  
**Орчин:** Fedora Linux

## Ашигласан хэрэгслүүд

### Java

```text
openjdk version "21.0.13.1" 2026-11-17
OpenJDK Runtime Environment (Red_Hat-21.0.13.1.2-1) (build 21.0.13.1+2)
OpenJDK 64-Bit Server VM (Red_Hat-21.0.13.1.2-1) (build 21.0.13.1+2, mixed mode, sharing)
```

### Maven

```text
Apache Maven 3.9.11 (Red Hat 3.9.11-5)
Maven home: /usr/share/maven
Java version: 21.0.8, vendor: JetBrains s.r.o., runtime: /home/asaku/android-studio/jbr
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "7.3.6-100.fc43.x86_64", arch: "amd64", family: "unix"
```

## A. FSM загвар

Бохь зарагч машины IDLE, READY, SOLD_OUT гэсэн гурван төлөв болон тэдгээрийн хоорондох шилжилтийг спецификацийн дагуу загварчлав.

```mermaid
stateDiagram-v2
    [*] --> IDLE : constructor [n > 0]
    [*] --> SOLD_OUT : constructor [n == 0]

    IDLE --> READY : insertCoin / hasCoin=true (true)
    IDLE --> IDLE : ejectCoin / ignore (false)
    IDLE --> IDLE : turnCrank / ignore (false)
    IDLE --> IDLE : refill [n > 0] / add stock (true)

    READY --> READY : insertCoin / return extra coin (false)
    READY --> IDLE : ejectCoin / return coin (true)
    READY --> IDLE : turnCrank [gumballs > 1] / dispense (true)
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / dispense (true)
    READY --> READY : refill [n > 0] / add stock (true)

    SOLD_OUT --> SOLD_OUT : insertCoin / return coin (false)
    SOLD_OUT --> SOLD_OUT : ejectCoin / ignore (false)
    SOLD_OUT --> SOLD_OUT : turnCrank / ignore (false)
    SOLD_OUT --> IDLE : refill [n > 0] / add stock (true)
```

Нийт 13 шилжилт болон эхлэх 2 төлөв байна. refill(n <= 0) үед false буцааж, тухайн төлөв болон өгөгдлийг өөрчлөхгүй.


## B. Шилжилтийн тест

| № | Эх төлөв | Event | Guard | Очих төлөв | Тестийн нэр |
|---|---|---|---|---|---|
| 1 | Эхлэл | constructor | n > 0 | IDLE | initialIdle |
| 2 | Эхлэл | constructor | n == 0 | SOLD_OUT | initialSoldOut |
| 3 | IDLE | insertCoin | - | READY | idleInsertCoin |
| 4 | IDLE | ejectCoin | - | IDLE | idleEjectCoin |
| 5 | IDLE | turnCrank | - | IDLE | idleTurnCrank |
| 6 | IDLE | refill | n > 0 | IDLE | idleRefill |
| 7 | READY | insertCoin | - | READY | readyInsertCoin |
| 8 | READY | ejectCoin | - | IDLE | readyEjectCoin |
| 9 | READY | turnCrank | gumballs > 1 | IDLE | readyTurnCrankWithStock |
| 10 | READY | turnCrank | gumballs == 1 | SOLD_OUT | readyTurnCrankLastGumball |
| 11 | READY | refill | n > 0 | READY | readyRefill |
| 12 | SOLD_OUT | insertCoin | - | SOLD_OUT | soldOutInsertCoin |
| 13 | SOLD_OUT | ejectCoin | - | SOLD_OUT | soldOutEjectCoin |
| 14 | SOLD_OUT | turnCrank | - | SOLD_OUT | soldOutTurnCrank |
| 15 | SOLD_OUT | refill | n > 0 | IDLE | soldOutRefill |
| 16 | Дурын | refill | n <= 0 | Өөрчлөлтгүй | invalidRefillDoesNotChangeState |

Шилжилтийн хамралт: 13/13 буюу 100%.

Нэмэлтээр эхлэх хоёр төлөв болон refill-ийн буруу оролтыг шалгасан.

Шилжилтийн тестүүд амжилттай болсон нь шалгасан нөхцөлүүдэд төлөв, буцаах утга болон бохины тоо зөв байгааг харуулж байна. Гэхдээ бүх боломжит дараалал болон дотоод төлөвийн бүх хувьсагч зөв гэсэн баталгаа болохгүй.


```text
[INFO] Tests run: 16, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.044 s -- in mn.edu.must.sqat.GumballMachineTest
[INFO] Tests run: 16, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
```
[Бүтэн гаралт](results/mvn-test-B.txt)

## C. Bounded model checker

ExplorerTest нь дөрвөн event-ийг 0-5 хүртэлх гүнээр, эхний бохины 0, 1, 3 гэсэн утгуудад бүрэн шалгасан.

Шалгасан инвариантууд:

- I1: gumballs >= 0
- I2: SOLD_OUT төлөв нь бохь дууссан нөхцөлтэй эквивалент байна.
- I3: hasCoin нь READY төлөвтэй эквивалент байна.

### Checker-ийн үр дүн


```text
checked=4095
violations=196
counterexample=initial=1, sequence=[insertCoin, turnCrank], violated=I3, state=SOLD_OUT, hasCoin=true
```

Хамгийн богино сөрөг жишээ нь нэг бохьтой машинаас эхлэн insertCoin(), turnCrank() гэсэн хоёр үйлдэл хийхэд гарсан.

Сүүлийн бохийг гаргасны дараа машин SOLD_OUT төлөвт шилжсэн боловч hasCoin=true хэвээр үлдэж I3 инвариант зөрчигдсөн. B хэсгийн readyTurnCrankLastGumball тест нь төлөв болон бохины тоог шалгасан боловч hasCoin утгыг шалгаагүй учраас уг алдааг илрүүлээгүй.

[Checker-ийн бүтэн гаралт](results/checker-bug.txt)
