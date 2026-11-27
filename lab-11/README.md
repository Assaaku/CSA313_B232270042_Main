# Лаборатори №11 — Mutation testing / PIT

## Оюутны мэдээлэл

- **Нэр:** Батбилэг Тэмүүлэн
- **Оюутны код:** B232270042
- **Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест

## Орчин

### java -version

```text
openjdk version "21.0.13" 2026-10-20
OpenJDK Runtime Environment (Red_Hat-21.0.13.0.9-3) (build 21.0.13+9)
OpenJDK 64-Bit Server VM (Red_Hat-21.0.13.0.9-3) (build 21.0.13+9, mixed mode, sharing)
```

### mvn -version

```text
Apache Maven 3.9.11 (Red Hat 3.9.11-5)
Maven home: /usr/share/maven
Java version: 21.0.8, vendor: JetBrains s.r.o., runtime: /home/asaku/android-studio/jbr
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "7.2.15-100.fc43.x86_64", arch: "amd64", family: "unix"
```

## Зорилго

Энэ лабораторийн ажлаар ScholarshipCalculator классын тестийн чанарыг PIT mutation testing ашиглан хэмжиж, JaCoCo coverage болон mutation coverage-ийн ялгааг судлав.

Эхний сул assertion бүхий тестүүдийг ажиллуулж хэмжилт хийсний дараа амьд үлдсэн мутантуудыг ангилж, assertion болон зааг утгын тестүүдийг сайжруулах зорилготой.

---

## Эхний хэмжилт

Starter тестийн багц нийт 6 тесттэй бөгөөд бүгд амжилттай ажилласан.

```text
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

### JaCoCo

| Үзүүлэлт | Covered | Missed | Coverage |
|---|---:|---:|---:|
| Line | 25 | 0 | 100% |
| Branch | 38 | 3 | 92.7% |

![Initial JaCoCo report](screenshots/jacoco-start.png)

### PIT

```text
Generated 63 mutations Killed 17 (27%)
Mutations with no coverage 0. Test strength 27%
```

| Үзүүлэлт | Тоо |
|---|---:|
| Generated | 63 |
| Killed | 17 |
| Survived | 46 |
| No coverage | 0 |
| Mutation Coverage | 27% |
| Test Strength | 27% |

Line coverage 100% байгаа нь кодын бүх мөр ажилласан гэсэн үг боловч тухайн мөрүүдийн үр дүнг зөв шалгасан гэсэн баталгаа биш. Эхний тестүүд assertNotNull болон утгын муж шалгах assertTrue ашигласан тул олон буруу үр дүн тестийг унагаагүй. Үүний улмаас 100% line coverage-тэй боловч mutation coverage ердөө 27% гарсан.

Нотолгоо:

- results/mvn-verify-start.txt
- results/jacoco-start.csv
- results/pit-start.txt
- results/mutations-start.xml

---

## Хэсэг A — Амьд үлдсэн мутантуудын ангилал

PIT эхний хэмжилтээр нийт 46 SURVIVED мутант илрүүлсэн. Ижил мөр болон ижил шалтгаантай мутантуудыг ID-аар бүлэглэн хүснэгтэд оруулсан.

### letterGrade()

| ID | Мөр | PIT мутацийн тайлбар | Тоо | Ангилал | Үндэслэл ба арга хэмжээ |
|---|---:|---|---:|---|---|
| 01–02 | 20 | changed conditional boundary | 2 | Тест дутуу | 0 болон 100 онооны зөвшөөрөгдөх зааг өөрчлөгдөнө. Яг 0, 100 утгыг шалгана. |
| 03 | 23 | changed conditional boundary | 1 | Тест дутуу | 90 онооны ангилал өөрчлөгдөнө. 90 болон 89.99 утгыг шалгана. |
| 04–05 | 23 | removed conditional — false / true | 2 | Тест дутуу | A дүнгийн нөхцөлийг алгасах эсвэл тогтмол болгоход буруу дүн буцна. A болон бусад дүнг assertEquals ашиглан шалгана. |
| 06 | 23 | replaced return value with "" | 1 | Тест дутуу | Хоосон string нь A дүн биш боловч assertNotNull-ийг давна. Яг A утга шалгана. |
| 07 | 24 | changed conditional boundary | 1 | Тест дутуу | 80 онооны ангилал өөрчлөгдөнө. 80 болон 79.99 утгыг шалгана. |
| 08–09 | 24 | removed conditional — false / true | 2 | Тест дутуу | B дүнгийн нөхцөл өөрчлөгдөхөд буруу үсгэн дүн буцна. B болон доод ангиллын үр дүнг шалгана. |
| 10 | 24 | replaced return value with "" | 1 | Тест дутуу | Хоосон string-ийг assertNotNull илрүүлэхгүй. Яг B утгыг шалгана. |
| 11 | 25 | changed conditional boundary | 1 | Тест дутуу | 70 онооны ангилал өөрчлөгдөнө. 70 болон 69.99 утгыг шалгана. |
| 12–13 | 25 | removed conditional — false / true | 2 | Тест дутуу | C дүнгийн нөхцөл өөрчлөгдөхөд бодит үр дүн өөрчлөгдөнө. Яг үсгэн дүнг шалгана. |
| 14 | 25 | replaced return value with "" | 1 | Тест дутуу | Хоосон string нь зөв үр дүн биш. Яг C утгыг шалгана. |
| 15 | 26 | changed conditional boundary | 1 | Тест дутуу | 60 оноо D биш F болох боломжтой. 60 болон 59.99 утгыг шалгана. |
| 16–17 | 26 | removed conditional — false / true | 2 | Тест дутуу | D болон F ангиллын ялгаа алдагдана. Хоёр ангиллыг assertEquals ашиглан шалгана. |
| 18 | 26 | replaced return value with "" | 1 | Тест дутуу | Хоосон string нь D дүн биш. Яг D утгыг шалгана. |
| 19 | 27 | replaced return value with "" | 1 | Тест дутуу | Хоосон string нь F дүн биш. Яг F утгыг шалгана. |

letterGrade() дээр нийт 19 мутант амьд үлдсэн.

### gpa()

| ID | Мөр | PIT мутацийн тайлбар | Тоо | Ангилал | Үндэслэл ба арга хэмжээ |
|---|---:|---|---:|---|---|
| 20 | 36 | Changed switch default to be first case | 1 | Тест дутуу | Default салааны өөрчлөлт F дүнгийн голчийг буруу тооцоход хүргэнэ. F дүнгийн голчийг яг 0.0 гэж шалгаснаар B1 шатанд энэ мутант баригдсан. |
| 21 | 38 | Replaced double addition with subtraction | 1 | Тест дутуу | B дүнгийн 3 оноог нэмэхийн оронд хасвал голч буруу гарна. Яг 3.0 болон холимог дүнгийн голчийг шалгана. |
| 22 | 40 | Replaced double addition with subtraction | 1 | Тест дутуу | D дүнгийн 1 оноог хасахад голч буруу гарна. Яг 1.0 утгыг шалгана. |
| 23 | 44 | replaced double return with 0.0d | 1 | Тест дутуу | 0.0 нь зөвшөөрөгдөх мужид байгаа боловч бүх дүнгийн зөв голч биш. Тооцоолсон голчийг assertEquals ашиглан шалгана. |

gpa() дээр нийт 4 мутант амьд үлдсэн.

### scholarship()

| ID | Мөр | PIT мутацийн тайлбар | Тоо | Ангилал | Үндэслэл ба арга хэмжээ |
|---|---:|---|---:|---|---|
| 24–25 | 48 | changed conditional boundary | 2 | Тест дутуу | Оролтын зөвшөөрөгдөх хязгаар өөрчлөгдөнө. GPA 0, 4 болон credits 0 утгыг шалгана. |
| 26 | 48 | removed conditional — true | 1 | Тест дутуу | Validation-ийн нэг нөхцөл тогтмол болж оролтын шалгалт алдагдана. Сөрөг GPA, GPA 4-өөс их болон сөрөг credit-ийг тусад нь шалгана. |
| 27–28 | 51 | removed equality check — false / true | 2 | Тест дутуу | Сахилгын зөрчилтэй болон зөрчилгүй оюутны ялгаа алдагдана. Хоёр нөхцөлийн яг үр дүнг шалгана. |
| 29–30 | 52 | changed conditional boundary | 2 | Тест дутуу | 100 хувийн тэтгэлгийн GPA 3.8 болон credits 15 зааг өөрчлөгдөнө. Зааг дээр болон доор шалгана. |
| 31–32 | 52 | removed conditional — false | 2 | Тест дутуу | 100 хувийн тэтгэлгийн хоёр нөхцөлийн аль нэгийг тогтмол болгоход шийдвэр өөрчлөгдөнө. GPA болон credit-ийг бие даан өөрчилж шалгана. |
| 33–34 | 52 | removed conditional — true | 2 | Тест дутуу | GPA болон credit-ийн шалгалтын аль нэг алдагдахад буруу тэтгэлэг олгогдоно. Нэг нөхцөл хангагдсан, нөгөө хангагдаагүй тохиолдлыг шалгана. |
| 35 | 52 | replaced int return with 0 | 1 | Тест дутуу | 100 хувийн оронд 0 буцаахад мужийн assertion давна. Яг 100 утгыг шалгана. |
| 36–37 | 53 | changed conditional boundary | 2 | Тест дутуу | 70 хувийн тэтгэлгийн GPA 3.4 болон credits 12 зааг өөрчлөгдөнө. Яг зааг утгуудыг шалгана. |
| 38–39 | 53 | removed conditional — false | 2 | Тест дутуу | 70 хувийн нөхцөлийн аль нэг тогтмол болоход тэтгэлгийн шийдвэр өөрчлөгдөнө. GPA болон credit-ийн хослолыг шалгана. |
| 40–41 | 53 | removed conditional — true | 2 | Тест дутуу | Шаардлагатай GPA эсвэл credit хангаагүй байхад буруу тэтгэлэг олгогдож болно. Нөхцөлүүдийг тус тусад нь шалгана. |
| 42 | 53 | replaced int return with 0 | 1 | Тест дутуу | 70 хувийн оронд 0 буцаахад сул assertion алдаа илрүүлэхгүй. Яг 70 утгыг шалгана. |
| 43 | 54 | changed conditional boundary | 1 | Тест дутуу | GPA 3.0 зааг дээр 50 хувийн тэтгэлэг өөрчлөгдөнө. Яг 3.0 болон түүнээс бага утгыг шалгана. |
| 44–45 | 54 | removed conditional — false / true | 2 | Тест дутуу | 50 болон 0 хувийн тэтгэлгийн ялгаа алдагдана. Яг үр дүнг шалгана. |
| 46 | 54 | replaced int return with 0 | 1 | Тест дутуу | 50 хувийн оронд 0 буцаахад мужийн assertion давна. Яг 50 утгыг шалгана. |

scholarship() дээр нийт 23 мутант амьд үлдсэн.

### Ангиллын нэгтгэл

| Метод | SURVIVED |
|---|---:|
| letterGrade | 19 |
| gpa | 4 |
| scholarship | 23 |
| Нийт | 46 |

Амьд мутант бүрийг мөрийн дугаар, PIT тайлбар болон mutation ID-аар бүртгэсэн. Одоогоор ямар ч мутантыг зөвхөн амьд үлдсэн гэсэн шалтгаанаар equivalent гэж дүгнээгүй.

Дараагийн шатанд assertion-уудыг сайжруулж, зааг утгын тестүүдийг нэмсний дараа үлдсэн мутантуудыг дахин шинжилнэ.

Бүтэн жагсаалт: [surviving-mutants.txt](results/surviving-mutants.txt)


---

## Хэсэг B — Тестийн чанарыг сайжруулах

### B1 — Assertion-уудыг хүчтэй болгох

Starter-ийн 6 тестийн оролтуудыг хэвээр үлдээж, сул assertion-уудыг тодорхой утга шалгах assertion-аар сольсон.

Өмнөх хувилбар:

```java
assertNotNull(calc.letterGrade(95));
```

Сайжруулсан хувилбар:

```java
assertEquals("A", calc.letterGrade(95));
```

GPA-ийн хувьд зөвхөн 0-4 мужид байгаа эсэхийг шалгахын оронд бодит тооцоолсон үр дүнг шалгасан.

```java
assertEquals(3.5, calc.gpa(new double[]{95, 85}), 0.000001);
assertEquals(1.5, calc.gpa(new double[]{75, 65}), 0.000001);
assertEquals(0.0, calc.gpa(new double[]{40}), 0.000001);
```

Тэтгэлгийн хувьд 0-100 муж шалгахын оронд 100, 70, 50 болон 0 гэсэн тодорхой үр дүнг assertEquals ашиглан шалгасан.

JUnit үр дүн:

```text
Tests run: 6, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

PIT үр дүн:

```text
Generated 63 mutations Killed 45 (71%)
Mutations with no coverage 0. Test strength 71%
```

Тестийн тоо өөрчлөгдөөгүй боловч 28 нэмэлт мутант баригдсан. Энэ нь assertion-ийн чанар тестийн тооноос дутахгүй чухал болохыг харуулсан.

B1-ийн дараа 18 мутант амьд үлдсэн.

Нотолгоо:

- [JUnit output](results/mvn-test-B1.txt)
- [PIT output](results/pit-B1.txt)
- [PIT XML](results/mutations-B1.xml)

### B2 — Зааг утгын тестүүд

B1-ийн дараа 13 нэмэлт тестийн метод оруулж, нийт тестийн тоог 19 болгосон.

#### Letter grade

| Оролт | Хүлээгдэж буй үр дүн |
|---:|---|
| 100 | A |
| 90 | A |
| 89.99 | B |
| 80 | B |
| 79.99 | C |
| 70 | C |
| 69.99 | D |
| 60 | D |
| 59.99 | F |
| 0 | F |
| -0.01 | IllegalArgumentException |
| 100.01 | IllegalArgumentException |

Эдгээр тестүүд нь нөхцөлийн зааг өөрчлөгдсөн мутантуудыг илрүүлнэ.

#### GPA

| Үсгэн дүн | Хүлээгдэж буй GPA |
|---|---:|
| A | 4.0 |
| B | 3.0 |
| C | 2.0 |
| D | 1.0 |
| F | 0.0 |

Үсгэн дүн бүрийн GPA утгыг тусад нь шалгасан. Мөн олон элементтэй массивын дундаж, null, хоосон массив болон массив доторх буруу оноог шалгасан.

```java
assertEquals(
    2.0,
    calc.gpa(new double[]{95, 85, 75, 65, 55}),
    0.000001
);
```

#### Scholarship

| GPA | Credits | Violation | Expected |
|---:|---:|---|---:|
| 3.8 | 15 | false | 100 |
| 3.7999 | 15 | false | 70 |
| 3.8 | 14 | false | 70 |
| 3.4 | 12 | false | 70 |
| 3.3999 | 12 | false | 50 |
| 3.4 | 11 | false | 50 |
| 3.0 | 0 | false | 50 |
| 2.9999 | 0 | false | 0 |
| 0.0 | 0 | false | 0 |
| 4.0 | 15 | false | 100 |
| 4.0 | 20 | true | 0 |

GPA болон credits нөхцөлүүдийг бие даан өөрчилж, short-circuit нөхцөлийн бүрэлдэхүүн хэсгүүдийг шалгасан. Мөн GPA 0-ээс бага, 4-өөс их болон credits сөрөг байх нөхцөлийг шалгасан.

JUnit үр дүн:

```text
Tests run: 19, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

PIT үр дүн:

```text
Generated 63 mutations Killed 63 (100%)
Mutations with no coverage 0. Test strength 100%
```

B1-ийн дараа үлдсэн 18 мутант бүгд B2 шатанд баригдсан.

---

### Гурван хэмжилтийн харьцуулалт

| Үе шат | Tests | Generated | Killed | Survived | Mutation Coverage | Test Strength |
|---|---:|---:|---:|---:|---:|---:|
| Starter | 6 | 63 | 17 | 46 | 27% | 27% |
| B1 | 6 | 63 | 45 | 18 | 71% | 71% |
| B2 | 19 | 63 | 63 | 0 | 100% | 100% |

Хувийн нарийвчилсан утгууд:

- Starter: 26.98%
- B1: 71.43%
- B2: 100.00%

Assertion сайжруулснаар 28 мутант, зааг утгын болон нэмэлт тестүүдээр үлдсэн 18 мутант баригдсан.

Эцсийн mutation coverage 100% болсон нь лабораторийн 85%-ийн шаардлагыг давуулан биелүүлсэн.

### Эцсийн PIT тайлан

![Final PIT report](screenshots/pit-final.png)

Эцсийн хэмжилт:

```text
KILLED: 63
SURVIVED: 0
NO_COVERAGE: 0
```

Эхний 46 амьд мутант бүгд баригдсан тул тест дутуу гэсэн ангилал батлагдсан. 36-р мөрийн switch mutation мөн баригдсан бөгөөд equivalent гэж ангилах шаардлагагүй.

### JaCoCo харьцуулалт

| Үзүүлэлт | Эхлэл | Эцсийн |
|---|---:|---:|
| Line covered | 25/25 | 25/25 |
| Line coverage | 100% | 100% |
| Branch covered | 38/41 | 41/41 |
| Branch coverage | 92.7% | 100% |
| Mutation coverage | 27% | 100% |

Line coverage хэвээр үлдсэн боловч mutation coverage 27%-аас 100% хүртэл өссөн. Кодын мөрүүдийг ажиллуулах болон зөв үр дүнг баталгаажуулах нь ялгаатай ойлголт болох нь харагдсан.

Нотолгоо:

- [Initial PIT](results/pit-start.txt)
- [B1 PIT](results/pit-B1.txt)
- [B2 PIT](results/pit-B2.txt)
- [Mutation summary](results/mutation-summary.txt)
- [Initial JaCoCo](results/jacoco-start.csv)
- [Final JaCoCo](results/jacoco-final.csv)

---

## Хэсэг C — Гар мутацийн туршилт

### C1 — Conditional boundary mutation

ScholarshipCalculator.java файлын 52-р мөрийг түр өөрчилсөн.

Анхны код:

```java
if (gpa >= 3.8 && credits >= 15) return 100;
```

Мутацитай код:

```java
if (gpa > 3.8 && credits >= 15) return 100;
```

Яг 3.8 GPA болон 15 credits бүхий оюутанд 100 хувийн оронд 70 хувийн тэтгэлэг олгогдох болсон.

Тестийн үр дүн:

```text
Tests run: 19, Failures: 1, Errors: 0, Skipped: 0
BUILD FAILURE
```

Унасан тест:

```text
ScholarshipCalculatorTest.scholarship_hundredPercentBoundary
```

Бодит алдааны мөр:

```text
ScholarshipCalculatorTest.scholarship_hundredPercentBoundary:138 expected: <100> but was: <70>
```

B2 шатанд нэмсэн зааг утгын тест энэхүү мутацийг илрүүлсэн.

Нотолгоо: [Manual mutant output](results/mvn-test-manual-mutant.txt)

Туршилтын дараа git restore ашиглан эх кодыг сэргээсэн.

### C2 — Equivalent mutant

GPA функцын 31-р мөрийг түр өөрчилсөн.

Анхны код:

```java
if (scores == null || scores.length == 0) {
```

Equivalent mutant:

```java
if (scores == null || scores.length <= 0) {
```

Java массивын урт сөрөг утгатай байх боломжгүй тул хоёр нөхцөл null биш массивын бүх боломжит оролтод ижил үр дүн өгнө. Null оролтын хувьд short-circuit evaluation хэвээр үйлчлэх учраас ажиглагдах зан төлөв өөрчлөгдөхгүй бөгөөд ямар ч зөв функциональ тест энэ хоёр хувилбарыг ялгах боломжгүй.

Туршилтын үр дүн:

```text
Tests run: 19, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

Нотолгоо: [Equivalent mutant output](results/mvn-test-equivalent-mutant.txt)

Энэ нь PIT-ийн эцсийн тайлангаас үлдсэн мутант биш, equivalent mutation ойлголтыг харуулах зорилгоор тусад нь зохиосон жишээ юм.

### Эх кодыг сэргээсэн үр дүн

Хоёр гар мутацийн дараа эх кодыг сэргээж, Maven clean verify ажиллуулсан.

```text
Tests run: 19, Failures: 0, Errors: 0, Skipped: 0
BUILD SUCCESS
```

Starter commit 282e7dc болон эцсийн src/main хооронд ялгаа байхгүйг git diff ашиглан шалгасан.

Нотолгоо: [Restored build](results/mvn-verify-restored.txt)

---

## Үр дүнгийн файлууд

```text
results/
├── java-version.txt
├── maven-version.txt
├── jacoco-start.csv
├── jacoco-final.csv
├── mvn-verify-start.txt
├── mvn-test-B1.txt
├── mvn-verify-final.txt
├── mvn-verify-restored.txt
├── pit-start.txt
├── pit-B1.txt
├── pit-B2.txt
├── mutations-start.xml
├── mutations-B1.xml
├── mutations-B2.xml
├── surviving-mutants.txt
├── mutation-summary.txt
├── mvn-test-manual-mutant.txt
└── mvn-test-equivalent-mutant.txt

screenshots/
├── jacoco-start.png
└── pit-final.png
```

---

## Дүгнэлт

Code coverage нь кодын мөр болон салаанууд ажилласан эсэхийг хэмждэг бол mutation coverage нь тестүүд кодын зан төлөвийн өөрчлөлтийг илрүүлж чадаж байгаа эсэхийг хэмждэг. Эхний тестүүд line coverage 100% байсан ч сул assertion-уудаас шалтгаалан mutation coverage ердөө 27% гарсан. Assertion-уудыг тодорхой утга шалгадаг болгосноор тестийн тоог нэмэхгүйгээр mutation coverage 71% болсон. Зааг утгын болон нэмэлт тестүүдээр бүх 63 мутантыг барьж, mutation coverage 100%-д хүрсэн. Equivalent mutant-ийн туршилт нь кодын бүх өөрчлөлт зан төлөвийн өөрчлөлт үүсгэдэггүйг харуулсан. AI ашиглан бичүүлсэн тестүүд өндөр coverage өгч болох ч сул assertion болон орхигдсон зааг утгуудтай байж болох тул mutation testing ашиглан чанарыг шалгах хэрэгтэй. Иймээс code coverage, mutation testing болон specification-д тулгуурласан assertion-уудыг хамтад нь ашиглах нь илүү найдвартай тестийн багц бий болгоно.

---

## AI ашиглалт

AI туслахыг лабораторийн командуудыг дарааллуулах, мутантуудыг ангилах, assertion болон зааг утгын тестүүд боловсруулах, README тайланг эмхлэхэд ашигласан.

Бүх тест, JaCoCo болон PIT хэмжилтийг өөрийн Fedora Linux орчинд ажиллуулж шалгасан. Тайланд оруулсан тоон мэдээллийг results/ дотор хадгалсан бодит гаралтуудтай тулгасан.

Тестийн pipeline ирээдүйн лабуудад 'agent' байдлаар ажиллуулж турших боломжтой гэж үзэж байна аа. Ойрын ирээдүйд турших нөхцөл гарах үед энэ хэсэгт оруулна.