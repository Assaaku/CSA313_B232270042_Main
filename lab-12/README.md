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

