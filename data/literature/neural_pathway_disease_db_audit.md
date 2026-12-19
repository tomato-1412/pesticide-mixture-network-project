# 신경계 혼합물에서 표적·기능·질병까지의 근거 점검

> **이전 조사 기록(2026-12-18).** 아래 Hirano 2023의 접근 제한·초록 수준 판단은 [hirano_2023_fulltext_audit.md](hirano_2023_fulltext_audit.md)에서 갱신되었다. Fipronil 2.3 nM의 시험계는 **집파리 신경막**으로 확인되었으며 사람 GABA-A 시험의 33 nM와 구분해야 한다. [focus_assay_audit.csv](../database/focus_assay_audit.csv)를 우선한다.

확인일: 2026-12-18. **자료조사 기록**이다. 질병 연관성은 연구 주제의 생물학적 맥락이다. 이 자료만으로 혼합물의 인간 질병 유발을 주장하지 않는다.

## 조회 범위와 식별

PubChem PUG REST 이름 조회 6건, 사람 단백질 UniProtKB reviewed 기록 6건, 동일 accession의 Reactome 경로 매핑 6건을 조회했다. 각 요청의 URL, 반환 건수, 실패 여부는 `data/database/neural_target_crosswalk.json`에 있고 재실행 코드는 `experiment/scripts/fetch_neural_target_crosswalk.py`이다. 6/6 화합물·6/6 단백질·6/6 경로 조회 성공. 이는 **지정한 항목만의 조회**이며 전체 화학물질·전체 경로 목록의 완전성을 뜻하지 않는다. API 질환 주석은 사람 **유전자 변이**의 연관성이다.

| 성분 | PubChem CID | InChIKey | 식별·노출 주의 |
|---|---:|---|---|
| Deltamethrin | [40585](https://pubchem.ncbi.nlm.nih.gov/compound/40585) | OWZREIFADZCYQD-NSHGMRRFSA-N | 입체화학이 지정된 구조. |
| Permethrin | [40326](https://pubchem.ncbi.nlm.nih.gov/compound/40326) | RLLPVAHGXHCWKJ-UHFFFAOYSA-N | 시판 cis/trans 이성질체 비율을 이 CID만으로 알 수 없음. |
| Fipronil | [3352](https://pubchem.ncbi.nlm.nih.gov/compound/3352) | ZOCSXAVNDGMNBV-UHFFFAOYSA-N | 원자료 밖 성분. |
| Imidacloprid | [86287518](https://pubchem.ncbi.nlm.nih.gov/compound/86287518) | YWTYJOPNNQFBPC-UHFFFAOYSA-N | **이름 조회가 E 이성질체로 귀결됨**. [CID 86418](https://pubchem.ncbi.nlm.nih.gov/compound/86418)도 별도 등록. 논문의 상용 제제와 구조·이성질체가 완전히 같은지는 미확인. |
| Fenvalerate | [3347](https://pubchem.ncbi.nlm.nih.gov/compound/3347) | NYPJDWWKZLNGGM-UHFFFAOYSA-N | 여러 입체이성질체의 혼합물. Esfenvalerate와 혼동 금지. |
| Haloperidol | [3559](https://pubchem.ncbi.nlm.nih.gov/compound/3559) | LNEPOXFFQSENCJ-UHFFFAOYSA-N | 항정신병약. Haloperidol decanoate나 hydrochloride와 구분. |

## Na⁺ 채널은 무엇을 하는가

신경세포에 충분한 자극이 들어오면 **전압의존성 Na⁺ 채널(NaV)**이 열린다. Na⁺가 세포 안으로 흘러들어 막전위가 빠르게 올라가고 활동전위가 시작·전파된다. 채널은 곧 불활성화되고 K⁺ 흐름 등이 막전위를 회복시킨다. 따라서 Na⁺ 유입의 변화는 신경 신호의 **시작 시점, 발화 빈도, 전파**와 관련될 수 있다. 다만 형광염료로 잰 전체 Na⁺ 유입은 개별 NaV 아형의 활동전위 변화나 질병 발생을 직접 측정한 값이 아니다. [UniProt SCN1A](https://www.uniprot.org/uniprotkb/P35498/entry), [OECD AOP 442](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/adverse-outcome-pathway-on-binding-to-voltage-gate-sodium-channels-during-development-leading-to-cognitive-impairment_13a21ee2/3acd09e8-en.pdf).

사람 NaV 채널의 α 소단위는 여러 유전자가 만든다. `SCN1A/P35498`는 NaV1.1, `SCN2A/Q99250`는 NaV1.2, `SCN8A/Q9UQD0`는 NaV1.6이다. **동일한 ‘Na⁺ 채널’이라도 아형과 신경세포 종류에 따라 기능과 질병 관련성이 다르다.** Cao 2011의 Deltamethrin+Permethrin 실험은 TTX 민감성 채널을 시사하지만 특정 SCN1A·SCN2A·SCN8A를 구분하지 않았다.

## DB와 원문으로 확인한 경로·질병 연결

| 연결 | 식별자와 근거 | 종·실험계 | 근거 수준과 빈칸 |
|---|---|---|---|
| NaV → 활동전위 | [UniProt SCN1A P35498](https://rest.uniprot.org/uniprotkb/P35498.json); [OECD AOP 442](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/adverse-outcome-pathway-on-binding-to-voltage-gate-sodium-channels-during-development-leading-to-cognitive-impairment_13a21ee2/3acd09e8-en.pdf) | 사람 단백질 기능 주석 + 여러 실험계의 AOP | **기능 근거**. 혼합물 고유 결과 아님. Reactome의 [R-HSA-5576892](https://reactome.org/content/detail/R-HSA-5576892)는 심장 `Phase 0 - rapid depolarisation` 경로이므로 신경 경로로 인용하지 않음. |
| SCN1A 변이 → Dravet 증후군·발달성 뇌전증 | [UniProt P35498, DI-01023](https://www.uniprot.org/uniprotkb/P35498/entry); [MedlinePlus](https://medlineplus.gov/genetics/gene/scn1a/) | 인간 유전질환 | **유전학적 질병 연관**. 살충제 노출의 해당 변이 모방 또는 Dravet 발병 근거는 공란. |
| SCN8A 변이 → 발달성 뇌전증·인지장애 | [UniProt Q9UQD0, DI-03398·DI-03296](https://www.uniprot.org/uniprotkb/Q9UQD0/entry); [MedlinePlus](https://medlineplus.gov/genetics/gene/scn8a/) | 인간 유전질환 | **유전학적 질병 연관**. 사람 혼합 노출의 위험도는 공란. |
| Deltamethrin → NaV 기능 → 인지 | [OECD AOP 442](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/adverse-outcome-pathway-on-binding-to-voltage-gate-sodium-channels-during-development-leading-to-cognitive-impairment_13a21ee2/3acd09e8-en.pdf): MIE 1353, KE 1977(채널 kinetics), KE 1983(활동전위), KE 758(해마 생리), AO 402(인지 감소) | 주로 설치류, 일부 시험관계 | **공식 AOP의 생물학적 가설**. OECD는 초기 사건의 실증이 강하지만 후반 연결은 부족하다고 명시. Deltamethrin+Permethrin의 AOP 완주 실험은 공란. |
| Fipronil → GABA_A 전류 억제 | [Soualah et al. 2021](https://pubmed.ncbi.nlm.nih.gov/34912189/)의 α6β3γ2S·α6β3δ 수용체; [rat α1β2γ2L 연구](https://pubmed.ncbi.nlm.nih.gov/18660823/) | Xenopus 난모세포에 포유류 수용체/소뇌막 발현, 별도 쥐 수용체 | **개별 성분의 직접 전기생리 근거**. 조합 연구 Hirano의 세포생존율 상승 효과가 GABA_A 차단 때문에 생겼다는 검증은 공란. |
| GABA_A → 빠른 억제성 전달 | [Reactome R-HSA-977443](https://reactome.org/content/detail/R-HSA-977443), [UniProt GABRA1 P14867](https://rest.uniprot.org/uniprotkb/P14867.json) | 사람 경로·단백질 주석 | **경로 근거**. GABRA1은 α1 소단위다. Soualah의 주 실험은 α6이므로 이를 GABRA1 측정으로 쓰지 않음. |
| GABRA1 변이 → 결신·근간대 뇌전증 | [UniProt P14867, DI-00299·DI-03086](https://www.uniprot.org/uniprotkb/P14867/entry); [MedlinePlus](https://medlineplus.gov/genetics/gene/gabra1/) | 인간 유전질환 | **유전학적 질병 연관**. Fipronil과 사람 뇌전증의 인과 관계는 공란. |
| SLC6A3(DAT) → 시냅스 도파민 제거 | [Reactome R-HSA-379401](https://reactome.org/content/detail/R-HSA-379401); [UniProt Q01959](https://rest.uniprot.org/uniprotkb/Q01959.json) | 사람 단백질·경로 | **기능 근거**. Deltamethrin의 발달기 노출이 생쥐 DAT와 행동을 바꾼 [Richardson 2015](https://doi.org/10.1096/fj.14-260901)는 별도 실험. |
| SLC6A3 변이 → 파킨슨증-근긴장이상; ADHD는 가능성 연구 | [UniProt Q01959, DI-02782](https://www.uniprot.org/uniprotkb/Q01959/entry); [MedlinePlus SLC6A3](https://medlineplus.gov/genetics/gene/slc6a3/) | 인간 유전질환·관찰연구 | 파킨슨증-근긴장이상 연결은 **유전질환**. ADHD·자폐스펙트럼 연관은 연구 중이며 불명확하다고 NIH가 명시. 혼합물 관련 질병 위험은 공란. |
| Haloperidol → DRD2(D2 수용체) | [Reactome R-HSA-9654054](https://reactome.org/content/detail/R-HSA-9654054); [DrugBank DB00502](https://go.drugbank.com/drugs/DB00502/biointeractions); [UniProt DRD2 P14416](https://rest.uniprot.org/uniprotkb/P14416.json) | 사람 약물·수용체 경로 | **약물 표적 근거**. Fenvalerate가 DRD2에 직접 결합한다는 근거는 공란. Haloperidol 유발 강직은 치료 효능이 아니라 운동 부작용 관련 행동 지표. |

## 확대 후보의 실제 혼합 결과

| 조합 | 직접 실험·지표 | 확인된 판정 | 질병과의 접점·한계 |
|---|---|---|---|
| **Deltamethrin+Permethrin** | [Cao 2011](https://doi.org/10.1289/ehp.1003394): 생쥐 대뇌피질 일차 신경세포의 Na⁺ 유입. Permethrin 1, 3, 10, 30 µM와 Deltamethrin 농도 반응. [Ben Slimene 2026](https://doi.org/10.1016/j.neuro.2026.103468): 쥐의 발달기 공동 노출, 행동·해마 지표. | **세포 Na⁺ 지표에서는 Permethrin의 억제 방향 기능적 상호작용**. 행동·우울 유사 지표에서 상가 대비 상승/하강은 미검증. | OECD AOP의 활동전위·인지 연결은 맥락. Cao와 Ben Slimene의 측정값을 하나의 동일한 인과 실험으로 합치지 않음. |
| **Deltamethrin+Fipronil / Permethrin+Fipronil** | [Hirano 2023](https://pubmed.ncbi.nlm.nih.gov/38040083/): 포유류 신경세포 모델, 생존율·benchmark dose 및 조합지수. | 초록은 두 이원 조합 모두 **combination index <1**, 저자 판정 상승이라고 명시. 수치, 세포주, 농도, 표본 수는 원문 확인 전까지 미확인. | NaV와 GABA_A는 **개별 성분**의 별도 기전 연구. Hirano의 주요 사건은 미토콘드리아 전위·프로테아좀·자가포식. 특정 질환 발병은 측정하지 않음. |
| **Fenvalerate+Haloperidol** | [Mandhane & Chopde 1997](https://pubmed.ncbi.nlm.nih.gov/9357167/): 생쥐, fenvalerate 15/30/45 mg/kg, haloperidol 유발 강직(catalepsy). | PubMed 초록은 fenvalerate가 강직 반응을 **용량 의존적으로 약화**시켰다고 보고. 원문 표·단독군 구성·상호작용 통계는 아직 미확인. | 실제 **항정신병약 반응 변화** 후보. 조현병 증상 악화나 치료 효과 감소를 입증하지 않음. |
| **Deltamethrin+Imidacloprid** | [2025년 *Life* 원문](https://www.mdpi.com/2075-1729/15/4/538): 제브라피시 성체에 각 시판 제제 단독·혼합 노출. 행동, BDNF/수용체 유전자, 조직. | 혼합군에서 일부 지표가 단독군보다 더 변화. 저자는 `synergistic`이라고 표현하지만 분석은 일원 ANOVA와 Tukey 비교이며 **상가 예측 대비 검정은 확인되지 않음**. | 운동·뇌 조직 변화를 직접 관찰했으나 어류·상용 제제·사망률 영향. 인간 정신질환으로 환산 불가. |

### 기전 연구의 독립 검증과 주의점

- [Ming et al. 2025](https://doi.org/10.1038/s42003-025-09037-0)은 **Permethrin 단독**으로 생쥐 해마 Na⁺ 전류, 흥분성 시냅스 전류, 글루탐산 신호, 발작 감수성 변화를 보고했다. 제브라피시 `scn8aa` 기능 저하 실험도 있다. 이는 Deltamethrin+Permethrin 또는 Fipronil 혼합 실험이 아니다.
- 이 논문에서 NaV1.6 선택적 차단제로 기술한 **SYM2206은 AMPA 수용체 길항제이기도 하다**. 별도 [전기생리 연구](https://pubmed.ncbi.nlm.nih.gov/18687344/)는 SYM2206이 NaV1.6 전류도 막는다고 보고한다. 따라서 약물 구조실험의 결과를 단일 표적의 증명으로 읽지 않는다. [ICA-121431](https://pmc.ncbi.nlm.nih.gov/articles/PMC3718154/)도 NaV1.1/1.3에 훨씬 민감하며 NaV1.6 선택적 억제제가 아니다. 논문의 발작·전기생리 관찰 자체와 특정 아형 인과 해석을 분리한다.
- [OECD AOP 442](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/adverse-outcome-pathway-on-binding-to-voltage-gate-sodium-channels-during-development-leading-to-cognitive-impairment_13a21ee2/3acd09e8-en.pdf)은 발달기 NaV 표적에서 인지 저하까지의 가설을 구조화한다. **초기 사건의 근거와 뒤쪽 사건 간 인과는 강도가 다르다**는 자체 평가를 따랐다.
- Hirano 2023의 [OpenAlex 기록](https://api.openalex.org/works/https://doi.org/10.1016/j.tox.2023.153687)은 공개 원문 PDF를 ScienceDirect에 연결한다. 2026-12-18 직접 PDF 요청은 HTTP 403이었다. [Elsevier Content API 메타데이터](https://api.elsevier.com/content/article/pii/S0300483X23002743?httpAccept=text/xml)는 공개 저작물임을 확인했지만 표·본문을 반환하지 않았다. 따라서 정확한 조합지수·세포주·표본 수는 계속 **미확인**으로 둔다.

## 현재의 판단

1. **신경기능 하강 방향을 명확히 묻는 질문**에는 Deltamethrin+Permethrin이 적합하다. 세포 Na⁺ 유입에서 조합 반응이 직접 관찰됐다. 질병은 뇌전증·인지장애 관련 **경로 맥락**으로만 둔다.
2. **상승 방향을 명확히 묻는 질문**에는 Fipronil과 두 pyrethroid의 이원 조합이 유력하다. 현재 확인된 것은 Hirano **초록**의 조합지수 판정이다. 원문 조건 검증이 끝나기 전 수치·질병 결론은 보류한다.
3. **항정신병약의 운동 부작용 반응 변화**를 묻는 질문에는 Fenvalerate+Haloperidol이 실제 실험 후보로 새로 확인됐다. 초록만 확보되어 기전·통계의 깊이는 제한된다.
4. **정신질환 자체의 원인**으로 위 조합을 제시할 직접 인간 혼합 노출 근거는 이번 조회에서 확인되지 않았다. 강제수영·강직·제브라피시 불안 유사 행동은 임상 진단과 다르다.

## 재현 계약

- 화합물: PubChem PUG REST `GET /rest/pug/compound/name/{name}/property/InChIKey,IUPACName/JSON`, 이름 여섯 개. 이름 조회의 이성질체·염·제제 혼동은 수동 점검.
- 단백질: UniProt REST `GET /uniprotkb/{accession}.json`, 사람 `taxonId=9606`, reviewed 기록 여섯 개. `FUNCTION`과 `DISEASE` 주석만 채택.
- 경로: Reactome ContentService `GET /data/mapping/UniProt/{accession}/pathways`, 동일 accession 여섯 개. `speciesName=Homo sapiens`만 기록. 단백질이 참여하는 모든 경로가 해당 실험의 실제 작용 경로를 뜻하지 않음.
- 원문: 논문 DOI·PubMed·OECD 링크를 각 결과 옆에 남김. 원문 부재는 `미확인`으로 표시.
