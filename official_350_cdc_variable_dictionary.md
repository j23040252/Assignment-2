# Official CDC BRFSS 2023 350-Variable Codebook & Audit Dictionary
Reference Document: 2023-calculated-variables-version4-508.pdf (CDC BRFSS 2023)

| # | Variable Name | Type & Length | Official CDC Variable Description | Action | Filtering Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | _STATE | Numeric (8) | STATE FIPS CODE | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 2 | FMONTH | Numeric (8) | FILE MONTH | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 3 | IDATE | Character (8) | INTERVIEW DATE | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 4 | IMONTH | Character (2) | INTERVIEW MONTH | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 5 | IDAY | Character (2) | INTERVIEW DAY | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 6 | IYEAR | Character (4) | INTERVIEW YEAR | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 7 | DISPCODE | Numeric (8) | FINAL DISPOSITION | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 8 | SEQNO | Character (10) | ANNUAL SEQUENCE NUMBER | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 9 | _PSU | Numeric (8) | PRIMARY SAMPLING UNIT | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 10 | CTELENM1 | Numeric (8) | CORRECT TELEPHONE NUMBER? | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 11 | PVTRESD1 | Numeric (8) | PRIVATE RESIDENCE? | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 12 | COLGHOUS | Numeric (8) | DO YOU LIVE IN COLLEGE HOUSING? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 13 | STATERE1 | Numeric (8) | RESIDENT OF STATE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 14 | CELPHON1 | Numeric (8) | CELLULAR TELEPHONE | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 15 | LADULT1 | Numeric (8) | ARE YOU 18 YEARS OF AGE OR OLDER? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 16 | NUMADULT | Numeric (8) | NUMBER OF ADULTS IN HOUSEHOLD | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 17 | RESPSLC1 | Numeric (8) | RESPONDENT SELECTION | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 18 | LANDSEX2 | Numeric (8) | ARE YOU MALE OR FEMALE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 19 | LNDSXBRT | Numeric (8) | WHAT WAS YOUR SEX AT BIRTH? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 20 | SAFETIME | Numeric (8) | SAFE TIME TO TALK? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 21 | CTELNUM1 | Numeric (8) | CORRECT PHONE NUMBER? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 22 | CELLFON5 | Numeric (8) | IS THIS A CELL PHONE? | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 23 | CADULT1 | Numeric (8) | ARE YOU 18 YEARS OF AGE OR OLDER? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 24 | CELLSEX2 | Numeric (8) | ARE YOU MALE OR FEMALE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 25 | CELSXBRT | Numeric (8) | WHAT WAS YOUR SEX AT BIRTH? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 26 | PVTRESD3 | Numeric (8) | DO YOU LIVE IN A PRIVATE RESIDENCE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 27 | CCLGHOUS | Numeric (8) | DO YOU LIVE IN COLLEGE HOUSING? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 28 | CSTATE1 | Numeric (8) | DO YOU CURRENTLY LIVE IN  ____(STATE)___ | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 29 | LANDLINE | Numeric (8) | DO YOU ALSO HAVE A LANDLINE TELEPHONE? | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 30 | HHADULT | Numeric (8) | NUMBER OF ADULTS IN HOUSEHOLD | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 31 | SEXVAR | Numeric (8) | SEX OF RESPONDENT | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 32 | GENHLTH | Numeric (8) | GENERAL HEALTH | REMOVE | Category 2: Subjective self-perception / mental rating bias. |
| 33 | PHYSHLTH | Numeric (8) | NUMBER OF DAYS PHYSICAL HEALTH NOT GOOD | REMOVE | Category 2: Subjective self-perception / mental rating bias. |
| 34 | MENTHLTH | Numeric (8) | NUMBER OF DAYS MENTAL HEALTH NOT GOOD | REMOVE | Category 2: Subjective self-perception / mental rating bias. |
| 35 | POORHLTH | Numeric (8) | POOR PHYSICAL OR MENTAL HEALTH | REMOVE | Category 2: Subjective self-perception / mental rating bias. |
| 36 | PRIMINS1 | Numeric (8) | WHAT IS CURRENT PRIMARY SOURCE OF HEALTH | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 37 | PERSDOC3 | Numeric (8) | HAVE PERSONAL HEALTH CARE PROVIDER? | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 38 | MEDCOST1 | Numeric (8) | COULD NOT AFFORD TO SEE DOCTOR | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 39 | CHECKUP1 | Numeric (8) | LENGTH OF TIME SINCE LAST ROUTINE CHECKU | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 40 | EXERANY2 | Numeric (8) | EXERCISE IN PAST 30 DAYS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 41 | EXRACT12 | Numeric (8) | TYPE OF PHYSICAL ACTIVITY | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 42 | EXEROFT1 | Numeric (8) | HOW MANY TIMES WALKING, RUNNING, JOGGING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 43 | EXERHMM1 | Numeric (8) | MINUTES OR HOURS WALKING, RUNNING, JOGGI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 44 | EXRACT22 | Numeric (8) | OTHER TYPE OF PHYSICAL ACTIVITY GIVING M | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 45 | EXEROFT2 | Numeric (8) | HOW MANY TIMES WALKING, RUNNING, JOGGING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 46 | EXERHMM2 | Numeric (8) | MINUTES OR HOURS WALKING, RUNNING, JOGGI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 47 | STRENGTH | Numeric (8) | HOW MANY TIMES DID YOU DO PHYSICAL ACTIV | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 48 | BPHIGH6 | Numeric (8) | EVER TOLD BLOOD PRESSURE HIGH | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 49 | BPMEDS1 | Numeric (8) | CURRENTLY TAKING PRESCRIPTION BLOOD PRES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 50 | CHOLCHK3 | Numeric (8) | HOW LONG SINCE CHOLESTEROL CHECKED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 51 | TOLDHI3 | Numeric (8) | EVER TOLD CHOLESTEROL IS HIGH | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 52 | CHOLMED3 | Numeric (8) | CURRENTLY TAKING MEDICINE FOR HIGH CHOLE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 53 | CVDINFR4 | Numeric (8) | EVER DIAGNOSED WITH HEART ATTACK | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 54 | CVDCRHD4 | Numeric (8) | EVER DIAGNOSED WITH ANGINA OR CORONARY H | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 55 | CVDSTRK3 | Numeric (8) | EVER DIAGNOSED WITH A STROKE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 56 | ASTHMA3 | Numeric (8) | EVER TOLD HAD ASTHMA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 57 | ASTHNOW | Numeric (8) | STILL HAVE ASTHMA | REMOVE | Category 6: Sub-optimal skip-pattern missingness; superseded by _ASTHMS1. |
| 58 | CHCSCNC1 | Numeric (8) | (EVER TOLD) (YOU HAD) SKIN CANCER THAT I | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 59 | CHCOCNC1 | Numeric (8) | (EVER TOLD) (YOU HAD) MELANOMA OR ANY OT | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 60 | CHCCOPD3 | Numeric (8) | EVER TOLD YOU HAD C.O.P.D. EMPHYSEMA OR | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 61 | ADDEPEV3 | Numeric (8) | (EVER TOLD) YOU HAD A DEPRESSIVE DISORDE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 62 | CHCKDNY2 | Numeric (8) | EVER TOLD YOU HAVE KIDNEY DISEASE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 63 | HAVARTH4 | Numeric (8) | TOLD HAVE ARTHRITIS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 64 | DIABETE4 | Numeric (8) | (EVER TOLD) YOU HAD DIABETES | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 65 | DIABAGE4 | Numeric (8) | AGE WHEN FIRST TOLD YOU HAD DIABETES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 66 | MARITAL | Numeric (8) | MARITAL STATUS | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 67 | EDUCA | Numeric (8) | EDUCATION LEVEL | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 68 | RENTHOM1 | Numeric (8) | OWN OR RENT HOME | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 69 | NUMHHOL4 | Numeric (8) | HOUSEHOLD LANDLINE TELEPHONES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 70 | NUMPHON4 | Numeric (8) | RESIDENTIAL LANDLINE PHONES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 71 | CPDEMO1C | Numeric (8) | DO YOU HAVE A CELL PHONE FOR YOUR PERSON | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 72 | VETERAN3 | Numeric (8) | ARE YOU A VETERAN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 73 | EMPLOY1 | Numeric (8) | EMPLOYMENT STATUS | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 74 | CHILDREN | Numeric (8) | NUMBER OF CHILDREN IN HOUSEHOLD | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 75 | INCOME3 | Numeric (8) | INCOME LEVEL | REMOVE | Category 5: Healthcare economics & general demographics (non-clinical). |
| 76 | PREGNANT | Numeric (8) | PREGNANCY STATUS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 77 | WEIGHT2 | Numeric (8) | REPORTED WEIGHT IN POUNDS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 78 | HEIGHT3 | Numeric (8) | REPORTED HEIGHT IN FEET AND INCHES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 79 | DEAF | Numeric (8) | ARE YOU DEAF OR DO YOU HAVE SERIOUS DIFF | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 80 | BLIND | Numeric (8) | BLIND OR DIFFICULTY SEEING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 81 | DECIDE | Numeric (8) | DIFFICULTY CONCENTRATING OR REMEMBERING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 82 | DIFFWALK | Numeric (8) | DIFFICULTY WALKING OR CLIMBING STAIRS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 83 | DIFFDRES | Numeric (8) | DIFFICULTY DRESSING OR BATHING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 84 | DIFFALON | Numeric (8) | DIFFICULTY DOING ERRANDS ALONE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 85 | FALL12MN | Numeric (8) | HAD FALL PAST TWELVE MONTHS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 86 | FALLINJ5 | Numeric (8) | INJURED IN FALL OR HAD TO SEE DOCTOR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 87 | SMOKE100 | Numeric (8) | SMOKED AT LEAST 100 CIGARETTES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 88 | SMOKDAY2 | Numeric (8) | FREQUENCY OF DAYS NOW SMOKING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 89 | USENOW3 | Numeric (8) | USE OF SMOKELESS TOBACCO PRODUCTS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 90 | ECIGNOW2 | Numeric (8) | DO YOU NOW USE E-CIGARETTES, OR VAPING P | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 91 | ALCDAY4 | Numeric (8) | DAYS IN PAST 30 HAD ALCOHOLIC BEVERAGE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 92 | AVEDRNK3 | Numeric (8) | AVG ALCOHOLIC DRINKS PER DAY IN PAST 30 | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 93 | DRNK3GE5 | Numeric (8) | BINGE DRINKING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 94 | MAXDRNKS | Numeric (8) | MOST DRINKS ON SINGLE OCCASION PAST 30 D | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 95 | FLUSHOT7 | Numeric (8) | ADULT FLU SHOT/SPRAY PAST 12 MOS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 96 | FLSHTMY3 | Numeric (8) | WHEN RECEIVED MOST RECENT SEASONAL FLU S | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 97 | PNEUVAC4 | Numeric (8) | PNEUMONIA SHOT EVER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 98 | SHINGLE2 | Numeric (8) | HAVE YOU EVER HAD THE SHINGLES OR ZOSTER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 99 | HIVTST7 | Numeric (8) | EVER TESTED H.I.V. | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 100 | HIVTSTD3 | Numeric (8) | MONTH AND YEAR OF LAST HIV TEST | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 101 | SEATBELT | Numeric (8) | HOW OFTEN USE SEATBELTS IN CAR? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 102 | DRNKDRI2 | Numeric (8) | DID YOU DRIVE AFTER HAVING TOO MUCH TO D | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 103 | COVIDPO1 | Numeric (8) | HAVE YOU EVER TESTED POSITIVE FOR COVID- | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 104 | COVIDSM1 | Numeric (8) | DO YOU CURRENTLY HAVE COVID-19 SYMPTOMS? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 105 | COVIDACT | Numeric (8) | DO LONG-TERM SYMPTOMS REDUCE ABILITY TO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 106 | PDIABTS1 | Numeric (8) | WHEN WAS YOUR LAST BLOOD TEST FOR HIGH B | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 107 | PREDIAB2 | Numeric (8) | EVER BEEN TOLD YOU HAVE PRE-DIABETES OR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 108 | DIABTYPE | Numeric (8) | WHAT TYPE OF DIABETES DO YOU HAVE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 109 | INSULIN1 | Numeric (8) | NOW TAKING INSULIN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 110 | CHKHEMO3 | Numeric (8) | TIMES CHECKED FOR GLYCOSYLATED HEMOGLOBI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 111 | EYEEXAM1 | Numeric (8) | LAST EYE EXAM WHERE PUPILS WERE DILATED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 112 | DIABEYE1 | Numeric (8) | WHEN WAS THE LAST TIME A THEY TOOK A PHO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 113 | DIABEDU1 | Numeric (8) | WHEN WAS THE LAST TIME YOU TOOK A COURSE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 114 | FEETSORE | Numeric (8) | EVER HAD FEET SORES OR IRRITATIONS LASTI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 115 | ARTHEXER | Numeric (8) | DR. SUGGEST USE OF PHYSICAL ACTIVITY OR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 116 | ARTHEDU | Numeric (8) | EVER TAKEN CLASS IN MANAGING ARTHRITIS O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 117 | LMTJOIN3 | Numeric (8) | LIMITED BECAUSE OF JOINT SYMPTOMS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 118 | ARTHDIS2 | Numeric (8) | DOES ARTHRITIS AFFECT WHETHER YOU WORK | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 119 | JOINPAI2 | Numeric (8) | HOW BAD WAS JOINT PAIN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 120 | LCSFIRST | Numeric (8) | HOW OLD WHEN YOU FIRST STARTED SMOKING? | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 121 | LCSLAST | Numeric (8) | HOW OLD WHEN YOU LAST SMOKED? | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 122 | LCSNUMCG | Numeric (8) | ON AVERAGE, HOW MANY CIGARETTES DO YOU S | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 123 | LCSCTSC1 | Numeric (8) | DID YOU HAVE A CT OR CAT SCAN? | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 124 | LCSSCNCR | Numeric (8) | WERE ANY CT OR CAT SCANS DONE TO CHECK F | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 125 | LCSCTWHN | Numeric (8) | WHEN DID YOU HAVE YOUR MOST RECENT CT OR | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 126 | HADMAM | Numeric (8) | HAVE YOU EVER HAD A MAMMOGRAM | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 127 | HOWLONG | Numeric (8) | HOW LONG SINCE LAST MAMMOGRAM | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 128 | CERVSCRN | Numeric (8) | HAVE YOU EVER HAD A CERVICAL CANCER SCRE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 129 | CRVCLCNC | Numeric (8) | TIME SINCE LAST CERVICAL CANCER SCREENIN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 130 | CRVCLPAP | Numeric (8) | HAVE A PAP TEST AND RECENT CERVICAL CANC | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 131 | CRVCLHPV | Numeric (8) | HAVE AN H.P.V. TEST AND RECENT CERVICAL | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 132 | HADHYST2 | Numeric (8) | HAD HYSTERECTOMY | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 133 | PSATEST1 | Numeric (8) | EVER HAD PSA TEST | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 134 | PSATIME1 | Numeric (8) | TIME SINCE MOST RECENT PSA TEST | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 135 | PCPSARS2 | Numeric (8) | WHAT WAS THE MAIN REASON YOU HAD THIS PS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 136 | PSASUGS1 | Numeric (8) | WHO FIRST SUGGESTED THIS P.S.A. TEST? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 137 | PCSTALK2 | Numeric (8) | DID YOU TALK ABOUT THE ADVANTAGES OR DIS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 138 | HADSIGM4 | Numeric (8) | EVER HAD SIGMOIDOSCOPY/COLONOSCOPY | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 139 | COLNSIGM | Numeric (8) | EVER HAD A COLONOSCOPY, SIGMOIDOSCOPY, O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 140 | COLNTES1 | Numeric (8) | HOW LONG HAS IT BEEN SINCE YOU HAD COLON | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 141 | SIGMTES1 | Numeric (8) | HOW LONG HAS IT BEEN SINCE YOU HAD SIGMO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 142 | LASTSIG4 | Numeric (8) | TIME SINCE LAST SIGMOIDOSCOPY/COLONOSCOP | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 143 | COLNCNCR | Numeric (8) | EVER HAD ANY OTHER KIND OF TEST FOR COLO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 144 | VIRCOLO1 | Numeric (8) | HAVE YOU EVER HAD A VIRTUAL COLONOSCOPY? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 145 | VCLNTES2 | Numeric (8) | HOW LONG HAS IT BEEN SINCE YOU HAD VIRTU | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 146 | SMALSTOL | Numeric (8) | EVER HAD STOOL TEST? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 147 | STOLTEST | Numeric (8) | HOW LONG SINCE YOU HAD STOOL TEST? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 148 | STOOLDN2 | Numeric (8) | EVER HAD STOOL DNA TEST? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 149 | BLDSTFIT | Numeric (8) | WAS TEST PART OF COLOGUARD TEST? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 150 | SDNATES1 | Numeric (8) | HOW LONG SINCE YOU HAD STOOL DNA? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 151 | CNCRDIFF | Numeric (8) | HOW MANY TYPES OF CANCER? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 152 | CNCRAGE | Numeric (8) | AGE TOLD HAD CANCER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 153 | CNCRTYP2 | Numeric (8) | TYPE OF CANCER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 154 | CSRVTRT3 | Numeric (8) | CURRENTLY RECEIVING TREATMENT FOR CANCER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 155 | CSRVDOC1 | Numeric (8) | WHAT TYPE OF DOCTOR PROVIDES MAJORITY OF | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 156 | CSRVSUM | Numeric (8) | DID YOU RECEIVE A SUMMARY OF CANCER TREA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 157 | CSRVRTRN | Numeric (8) | EVER RECEIVE INSTRUCTIONS FROM A DOCTOR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 158 | CSRVINST | Numeric (8) | INSTRUCTIONS WRITTEN OR PRINTED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 159 | CSRVINSR | Numeric (8) | DID HEALTH INSURANCE PAY FOR ALL OF YOUR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 160 | CSRVDEIN | Numeric (8) | EVER DENIED INSURANCE COVERAGE BECAUSE O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 161 | CSRVCLIN | Numeric (8) | PARTICIPATE IN CLINICAL TRIAL AS PART OF | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 162 | CSRVPAIN | Numeric (8) | CURRENTLY HAVE PHYSICAL PAIN FROM CANCER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 163 | CSRVCTL2 | Numeric (8) | IS PAIN UNDER CONTROL? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 164 | INDORTAN | Numeric (8) | TIMES USED AN INDOOR TANNING DEVICE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 165 | NUMBURN3 | Numeric (8) | NUMBER OF SUNBURNS IN PAST 12 MONTHS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 166 | SUNPRTCT | Numeric (8) | HOW OFTEN PROTECT YOURSELF FROM THE SUN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 167 | WKDAYOUT | Numeric (8) | HOW OFTEN OUTSIDE ON WEEKDAYS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 168 | WKENDOUT | Numeric (8) | HOW OFTEN OUTSIDE ON WEEKENDS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 169 | CIMEMLO1 | Numeric (8) | HAVE YOU EXPERIENCED DIFFICULTIES WITH T | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 170 | CDWORRY | Numeric (8) | ARE YOU WORRIED ABOUT THESE DIFFICULTIES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 171 | CDDISCU1 | Numeric (8) | HAVE YOU DISCUSSED YOUR DIFFICULTIES WIT | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 172 | CDHOUS1 | Numeric (8) | GIVEN UP DAY-TO-DAY CHORES DUE TO DIFFIC | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 173 | CDSOCIA1 | Numeric (8) | DOES DIFFICULTIES WITH THINKING OR MEMOR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 174 | CAREGIV1 | Numeric (8) | PROVIDED REGULAR CARE FOR FAMILY OR FRIE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 175 | CRGVREL4 | Numeric (8) | RELATIONSHIP OF PERSON TO WHOM YOU ARE G | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 176 | CRGVLNG1 | Numeric (8) | HOW LONG PROVIDED CARE FOR PERSON. | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 177 | CRGVHRS1 | Numeric (8) | HOW MANY HOURS DO YOU PROVIDE CARE FOR P | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 178 | CRGVPRB3 | Numeric (8) | WHAT IS THE MAJOR HEALTH PROBLEM, ILLNES | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 179 | CRGVALZD | Numeric (8) | DOES PERSON BEING CARED FOR HAVE ALZHEIM | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 180 | CRGVPER1 | Numeric (8) | MANAGED PERSONAL CARE | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 181 | CRGVHOU1 | Numeric (8) | MANAGED HOUSEHOLD TASKS | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 182 | CRGVEXPT | Numeric (8) | DO YOU EXPECT TO HAVE A RELATIVE YOU WIL | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 183 | LASTSMK2 | Numeric (8) | INTERVAL SINCE LAST SMOKED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 184 | STOPSMK2 | Numeric (8) | STOPPED SMOKING IN PAST 12 MONTHS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 185 | MENTCIGS | Numeric (8) | DO YOU USUALLY SMOKE MENTHOL CIGARETTES? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 186 | MENTECIG | Numeric (8) | DO YOU USUALLY USE MENTHOL E-CIGARETTES? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 187 | HEATTBCO | Numeric (8) | HAVE YOU HEARD OF HEATED TOBACCO PRODUCT | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 188 | FIREARM5 | Numeric (8) | ANY FIREARMS IN HOME | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 189 | GUNLOAD | Numeric (8) | ANY FIREARMS LOADED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 190 | LOADULK2 | Numeric (8) | ANY LOADED FIREARMS ALSO UNLOCKED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 191 | HASYMP1 | Numeric (8) | HEART ATTACK SYMPTOMS - JAW/BACK/NECK PA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 192 | HASYMP2 | Numeric (8) | HEART ATTACK SYMPTOMS - WEAK/LIGHT-HEADE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 193 | HASYMP3 | Numeric (8) | HEART ATTACK SYMPTOMS - CHEST PAIN/DISCO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 194 | HASYMP4 | Numeric (8) | HEART ATTACK SYMPTOMS - VISION PROBLEMS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 195 | HASYMP5 | Numeric (8) | HEART ATTACK SYMPTOMS - PAIN OR DISCOMFO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 196 | HASYMP6 | Numeric (8) | HEART ATTACK SYMPTOMS - SHORTNESS OF BRE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 197 | STRSYMP1 | Numeric (8) | STROKE SYMPTOMS - CONFUSION/TROUBLE SPEA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 198 | STRSYMP2 | Numeric (8) | STROKE SYMPTOMS - NUMBNESS OR WEAKNESS O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 199 | STRSYMP3 | Numeric (8) | STROKE SYMPTOMS - VISION PROBLEMS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 200 | STRSYMP4 | Numeric (8) | STROKE SYMPTOMS - CHEST PAIN/DISCOMFORT | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 201 | STRSYMP5 | Numeric (8) | STROKE SYMPTOMS - TROUBLE WALKING/DIZZIN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 202 | STRSYMP6 | Numeric (8) | STROKE SYMPTOMS - SEVERE HEADACHE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 203 | FIRSTAID | Numeric (8) | FIRST AID FOR HEART ATTACK AND STROKE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 204 | ASPIRIN | Numeric (8) | HOW OFTEN DO YOU TAKE AN ASPIRIN | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 205 | BIRTHSEX | Numeric (8) | ARE YOU MALE OR FEMALE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 206 | SOMALE | Numeric (8) | SEXUAL ORIENTATION | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 207 | SOFEMALE | Numeric (8) | SEXUAL ORIENTATION | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 208 | TRNSGNDR | Numeric (8) | DO YOU CONSIDER YOURSELF TO BE TRANSGEND | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 209 | MARIJAN1 | Numeric (8) | DURING THE PAST 30 DAYS, ON HOW MANY DAY | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 210 | MARJSMOK | Numeric (8) | DID YOU SMOKE MARIJUANA OR CANNABIS? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 211 | MARJEAT | Numeric (8) | DID YOU EAT MARIJUANA OR CANNABIS? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 212 | MARJVAPE | Numeric (8) | DID YOU VAPE MARIJUANA OR CANNABIS? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 213 | MARJDAB | Numeric (8) | DID YOU DAB MARIJUANA OR CANNABIS? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 214 | MARJOTHR | Numeric (8) | DID YOU USE MARIJUANA OR CANNABIS SOME O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 215 | USEMRJN4 | Numeric (8) | DURING THE PAST 30 DAYS, HOW DID YOU PRI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 216 | ACEDEPRS | Numeric (8) | LIVE WITH ANYONE DEPRESSED, MENTALLY ILL | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 217 | ACEDRINK | Numeric (8) | LIVE WITH A PROBLEM DRINKER/ALCOHOLIC? | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 218 | ACEDRUGS | Numeric (8) | LIVE WITH ANYONE WHO USED ILLEGAL DRUGS | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 219 | ACEPRISN | Numeric (8) | LIVE WITH ANYONE WHO SERVED TIME IN PRIS | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 220 | ACEDIVRC | Numeric (8) | WERE YOUR PARENTS DIVORCED/SEPERATED? | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 221 | ACEPUNCH | Numeric (8) | HOW OFTEN DID YOUR PARENTS BEAT EACH OTH | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 222 | ACEHURT1 | Numeric (8) | HOW OFTEN DID A PARENT PHYSICALLY HURT Y | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 223 | ACESWEAR | Numeric (8) | HOW OFTEN DID A PARENT SWEAR AT YOU? | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 224 | ACETOUCH | Numeric (8) | HOW OFTEN DID ANYONE EVER TOUCH YOU SEXU | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 225 | ACETTHEM | Numeric (8) | HOW OFTEN DID ANYONE MAKE YOU TOUCH THEM | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 226 | ACEHVSEX | Numeric (8) | HOW OFTEN DID ANYONE EVER FORCE YOU TO H | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 227 | ACEADSAF | Numeric (8) | DID AN ADULT MAKE YOU FEEL SAFE AND PROT | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 228 | ACEADNED | Numeric (8) | DID AN ADULT MAKE SURE BASIC NEEDS WERE | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 229 | IMFVPLA4 | Numeric (8) | WHERE DID YOU GET YOUR LAST FLU SHOT/VAC | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 230 | HPVADVC4 | Numeric (8) | EVER HAD AN H.P.V. VACCINATION? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 231 | HPVADSHT | Numeric (8) | NUMBER OF HPV SHOTS RECEIVED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 232 | TETANUS1 | Numeric (8) | RECEIVED TETANUS SHOT SINCE 2005? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 233 | COVIDVA1 | Numeric (8) | RECEIVED AT LEAST ONE COVID-19 VACCINATI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 234 | COVACGE1 | Numeric (8) | GOING TO GET VACCINATED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 235 | COVIDNU2 | Numeric (8) | NUMBER OF COVID-19 VACCINATIONS RECEIVED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 236 | LSATISFY | Numeric (8) | SATISFACTION WITH LIFE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 237 | EMTSUPRT | Numeric (8) | HOW OFTEN GET EMOTIONAL SUPPORT NEEDED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 238 | SDLONELY | Numeric (8) | HOW OFTEN DO YOU FEEL LONELY? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 239 | SDHEMPLY | Numeric (8) | HAVE YOU LOST EMPLOYMENT OR HAD HOURS RE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 240 | FOODSTMP | Numeric (8) | DURING THE PAST 12 MONTHS HAVE YOU RECEI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 241 | SDHFOOD1 | Numeric (8) | HOW OFTEN DID THE FOOD THAT YOU BOUGHT N | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 242 | SDHBILLS | Numeric (8) | WERE YOU NOT ABLE TO PAY YOUR BILLS? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 243 | SDHUTILS | Numeric (8) | WERE YOU NOT ABLE TO PAY UTILITY BILLS O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 244 | SDHTRNSP | Numeric (8) | HAS A LACK OF RELIABLE TRANSPORTATION KE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 245 | SDHSTRE1 | Numeric (8) | HOW OFTEN HAVE YOU FELT THIS KIND OF STR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 246 | RRCLASS3 | Numeric (8) | HOW DO OTHER PEOPLE USUALLY CLASSIFY YOU | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 247 | RRCOGNT2 | Numeric (8) | HOW OFTEN DO YOU THINK ABOUT YOUR RACE? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 248 | RRTREAT | Numeric (8) | WERE YOU TREATED WORSE THAN, THE SAME, O | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 249 | RRATWRK2 | Numeric (8) | HOW DO YOU FEEL YOU WERE TREATED AT WORK | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 250 | RRHCARE4 | Numeric (8) | WHEN SEEKING HEALTH CARE PAST 12 MONTHS, | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 251 | RRPHYSM2 | Numeric (8) | TIMES PAST 30 DAYS FELT PHYSICAL SYMPTOM | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 252 | RCSGEND1 | Numeric (8) | SEX OF CHILD | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 253 | RCSXBRTH | Numeric (8) | CHILD´S SEX AT BIRT | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 254 | RCSRLTN2 | Numeric (8) | RELATIONSHIP TO CHILD | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 255 | CASTHDX2 | Numeric (8) | HLTH PRO EVER SAID CHILD HAS ASTHMA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 256 | CASTHNO2 | Numeric (8) | CHILD STILL HAVE ASTHMA? | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 257 | QSTVER | Numeric (8) | QUESTIONNAIRE VERSION IDENTIFIER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 258 | QSTLANG | Numeric (8) | LANGUAGE IDENTIFIER | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 259 | _METSTAT | Numeric (8) | METROPOLITAN STATUS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 260 | _URBSTAT | Numeric (8) | URBAN/RURAL STATUS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 261 | MSCODE | Numeric (4) | METROPOLITAN STATUS CODE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 262 | _STSTR | Numeric (8) | SAMPLE DESIGN STRATIFICATION VARIABLE | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 263 | _STRWT | Numeric (8) | STRATUM WEIGHT | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 264 | _RAWRAKE | Numeric (8) | RAW WEIGHTING FACTOR USED IN RAKING | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 265 | _WT2RAKE | Numeric (8) | DESIGN WEIGHT USED IN RAKING | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 266 | _IMPRACE | Numeric (8) | IMPUTED RACE/ETHNICITY VALUE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 267 | _CHISPNC | Numeric (8) | CHILD HISPANIC, LATINO/A, OR SPANISH ORI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 268 | _CRACE1 | Numeric (8) | CHILD NON-HISPANIC RACE INCLUDING MULTIR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 269 | CAGEG | Numeric (8) | FOUR LEVEL CHILD AGE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 270 | _CLLCPWT | Numeric (8) | FINAL CHILD WEIGHT: LAND-LINE AND CELL-P | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 271 | _DUALUSE | Numeric (8) | DUAL PHONE USE CATEGORIES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 272 | _DUALCOR | Numeric (8) | DUAL PHONE USE CORRECTION FACTOR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 273 | _LLCPWT2 | Numeric (8) | TRUNCATED DESIGN WEIGHT USED IN ADULT CO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 274 | _LLCPWT | Numeric (8) | FINAL WEIGHT: LAND-LINE AND CELL-PHONE D | REMOVE | Category 1: Survey metadata, tracking IDs, and sampling weights. |
| 275 | _RFHLTH | Numeric (8) | ADULTS WITH GOOD OR BETTER HEALTH | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 276 | _PHYS14D | Numeric (8) | COMPUTED PHYSICAL HEALTH STATUS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 277 | _MENT14D | Numeric (8) | COMPUTED MENTAL HEALTH STATUS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 278 | _HLTHPL1 | Numeric (8) | HAVE ANY HEALTH INSURANCE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 279 | _HCVU653 | Numeric (8) | RESPONDENTS AGED 18-64 WITH HEALTH INSUR | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 280 | _TOTINDA | Numeric (8) | LEISURE TIME PHYSICAL ACTIVITY CALCULATE | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 281 | METVL12_ | Numeric (8) | ACTIVITY MET VALUE FOR FIRST ACTIVITY | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 282 | METVL22_ | Numeric (8) | ACTIVITY MET VALUE FOR SECOND ACTIVITY | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 283 | MAXVO21_ | Numeric (8) | ESTIMATED AGE-GENDER SPECIFIC MAXIMUM OX | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 284 | FC601_ | Numeric (8) | ESTIMATED FUNCTIONAL CAPACITY | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 285 | ACTIN13_ | Numeric (8) | ESTIMATED ACTIVITY INTENSITY FOR FIRST A | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 286 | ACTIN23_ | Numeric (8) | ESTIMATED ACTIVITY INTENSITY FOR SECOND | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 287 | PADUR1_ | Numeric (8) | MINUTES OF FIRST ACTIVITY | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 288 | PADUR2_ | Numeric (8) | MINUTES OF SECOND ACTIVITY | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 289 | PAFREQ1_ | Numeric (8) | PHYSICAL ACTIVITY FREQUENCY PER WEEK FOR | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 290 | PAFREQ2_ | Numeric (8) | PHYSICAL ACTIVITY FREQUENCY PER WEEK FOR | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 291 | _MINAC12 | Numeric (8) | MINUTES OF PHYSICAL ACTIVITY PER WEEK FO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 292 | _MINAC22 | Numeric (8) | MINUTES OF PHYSICAL ACTIVITY PER WEEK FO | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 293 | STRFREQ_ | Numeric (8) | STRENGTH ACTIVITY FREQUENCY PER WEEK | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 294 | PAMISS3_ | Numeric (8) | MISSING PHYSICAL ACTIVITY DATA | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 295 | PAMIN13_ | Numeric (8) | MINUTES OF PHYSICAL ACTIVITY PER WEEK FO | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 296 | PAMIN23_ | Numeric (8) | MINUTES OF PHYSICAL ACTIVITY PER WEEK FO | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 297 | PA3MIN_ | Numeric (8) | MINUTES OF TOTAL PHYSICAL ACTIVITY PER W | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 298 | PAVIG13_ | Numeric (8) | MINUTES OF VIGOROUS PHYSICAL ACTIVITY PE | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 299 | PAVIG23_ | Numeric (8) | MINUTES OF VIGOROUSPHYSICAL ACTIVITY PER | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 300 | PA3VIGM_ | Numeric (8) | MINUTES OF TOTAL VIGOROUS PHYSICAL ACTIV | REMOVE | Category 4: Structural missingness (>80% NaNs) from optional state modules. |
| 301 | _PACAT3 | Numeric (8) | PHYSICAL ACTIVITY CATEGORIES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 302 | _PAINDX3 | Numeric (8) | PHYSICAL ACTIVITY INDEX | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 303 | _PA150R4 | Numeric (8) | 150 MINUTE PHYSICAL ACTIVITY CALCULATED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 304 | _PA300R4 | Numeric (8) | 300 MINUTE PHYSICAL ACTIVITY CALCULATED | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 305 | _PA30023 | Numeric (8) | 300 MINUTE PHYSICAL ACTIVITY 2-LEVEL CAL | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 306 | _PASTRNG | Numeric (8) | MUSCLE STRENGTHENING RECOMMENDATION | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 307 | _PAREC3 | Numeric (8) | AEROBIC AND STRENGTHENING GUIDELINE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 308 | _PASTAE3 | Numeric (8) | AEROBIC AND STRENGTHENING (2-LEVEL) | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 309 | _RFHYPE6 | Numeric (8) | HIGH BLOOD PRESSURE CALCULATED VARIABLE | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 310 | _CHOLCH3 | Numeric (8) | CHOLESTEROL CHECKED CALCULATED VARIABLE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 311 | _RFCHOL3 | Numeric (8) | HIGH CHOLESTEROL CALCULATED VARIABLE | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 312 | _MICHD | Numeric (8) | RESPONDENTS THAT HAVE EVER REPORTED HAVI | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 313 | _LTASTH1 | Numeric (8) | LIFETIME ASTHMA CALCULATED VARIABLE | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 314 | _CASTHM1 | Numeric (8) | CURRENT ASTHMA CALCULATED VARIABLE | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 315 | _ASTHMS1 | Numeric (8) | COMPUTED ASTHMA STATUS | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 316 | _DRDXAR2 | Numeric (8) | RESPONDENTS DIAGNOSED WITH ARTHRITIS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 317 | _MRACE1 | Numeric (8) | CALCULATED NON-HISPANIC RACE INCLUDING M | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 318 | _HISPANC | Numeric (8) | HISPANIC, LATINO/A, OR SPANISH ORIGIN CA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 319 | _RACE | Numeric (8) | COMPUTED RACE-ETHNICITY GROUPING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 320 | _RACEG21 | Numeric (8) | COMPUTED NON-HISPANIC WHITES/ALL OTHERS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 321 | _RACEGR3 | Numeric (8) | COMPUTED FIVE LEVEL RACE/ETHNICITY CATEG | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 322 | _RACEPRV | Numeric (8) | COMPUTED RACE GROUPS USED FOR INTERNET P | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 323 | _SEX | Numeric (8) | CALCULATED SEX VARIABLE | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 324 | _AGEG5YR | Numeric (8) | REPORTED AGE IN FIVE-YEAR AGE CATEGORIES | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 325 | _AGE65YR | Numeric (8) | REPORTED AGE IN TWO AGE GROUPS CALCULATE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 326 | _AGE80 | Numeric (8) | IMPUTED AGE VALUE COLLAPSED ABOVE 80 | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 327 | _AGE_G | Numeric (8) | IMPUTED AGE IN SIX GROUPS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 328 | HTIN4 | Numeric (8) | COMPUTED HEIGHT IN INCHES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 329 | HTM4 | Numeric (8) | COMPUTED HEIGHT IN METERS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 330 | WTKG3 | Numeric (8) | COMPUTED WEIGHT IN KILOGRAMS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 331 | _BMI5 | Numeric (8) | COMPUTED BODY MASS INDEX | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 332 | _BMI5CAT | Numeric (8) | COMPUTED BODY MASS INDEX CATEGORIES | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 333 | _RFBMI5 | Numeric (8) | OVERWEIGHT OR OBESE CALCULATED VARIABLE | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 334 | _CHLDCNT | Numeric (8) | COMPUTED NUMBER OF CHILDREN IN HOUSEHOLD | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 335 | _EDUCAG | Numeric (8) | COMPUTED LEVEL OF EDUCATION COMPLETED CA | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 336 | _INCOMG1 | Numeric (8) | COMPUTED INCOME CATEGORIES | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 337 | _SMOKER3 | Numeric (8) | COMPUTED SMOKING STATUS | **RETAIN** | Core Clinical Feature: Retained for Personal Health Advisory & Risk Modeling. |
| 338 | _RFSMOK3 | Numeric (8) | CURRENT SMOKING CALCULATED VARIABLE | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 339 | _CURECI2 | Numeric (8) | CURRENT E-CIGARETTE USER CALCULATED VARI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 340 | DRNKANY6 | Numeric (8) | DRINK ANY ALCOHOLIC BEVERAGES IN PAST 30 | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 341 | DROCDY4_ | Numeric (8) | COMPUTED DRINK-OCCASIONS-PER-DAY | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 342 | _RFBING6 | Numeric (8) | BINGE DRINKING CALCULATED VARIABLE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 343 | _DRNKWK2 | Numeric (8) | COMPUTED NUMBER OF DRINKS OF ALCOHOL BEV | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 344 | _RFDRHV8 | Numeric (8) | HEAVY ALCOHOL CONSUMPTION  CALCULATED VA | REMOVE | Category 3: Multicollinearity & derived binary redundancy (VIF > 10). |
| 345 | _FLSHOT7 | Numeric (8) | FLU SHOT CALCULATED VARIABLE | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 346 | _PNEUMO3 | Numeric (8) | PNEUMONIA VACCINATION CALCULATED VARIABL | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 347 | _AIDTST4 | Numeric (8) | EVER BEEN TESTED FOR HIV CALCULATED VARI | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 348 | _RFSEAT2 | Numeric (8) | ALWAYS OR NEARLY ALWAYS WEAR SEAT BELTS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 349 | _RFSEAT3 | Numeric (8) | ALWAYS WEAR SEAT BELTS | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
| 350 | _DRNKDRV | Numeric (8) | DRINKING AND DRIVING | REMOVE | Category 1 & 5: Non-clinical survey question or unneeded demographic detail. |
