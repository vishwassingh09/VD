export type NewsDesk = 'international' | 'national' | 'maharashtra' | 'pune';

export interface NewsDeskMeta {
  key: NewsDesk;
  href: string;
  labelEn: string;
  labelMr: string;
  taglineEn: string;
  taglineMr: string;
}

export interface NewsArticle {
  id: string;
  desk: NewsDesk;
  categoryEn: string;
  categoryMr: string;
  locationEn: string;
  locationMr: string;
  dateEn: string;
  dateMr: string;
  headingEn: string;
  headingMr: string;
  subheadingEn: string;
  subheadingMr: string;
  photo?: string;
  photoAltEn?: string;
  photoAltMr?: string;
  photoCaptionEn?: string;
  photoCaptionMr?: string;
  bodyEn: string[];
  bodyMr: string[];
  featured?: boolean;
}

export const NEWS_DESKS: NewsDeskMeta[] = [
  {
    key: 'international',
    href: '/international',
    labelEn: 'International',
    labelMr: 'आंतरराष्ट्रीय',
    taglineEn: 'Global diplomacy, world economy, aviation & science.',
    taglineMr: 'जागतिक राजकारण, अर्थकारण, विमान वाहतूक व विज्ञान घडामोडी.',
  },
  {
    key: 'national',
    href: '/national',
    labelEn: 'National',
    labelMr: 'राष्ट्रीय',
    taglineEn: 'Parliament, national policy, defence, education & public affairs.',
    taglineMr: 'संसद, राष्ट्रीय धोरणे, संरक्षण, शिक्षण आणि देशभरातील घडामोडी.',
  },
  {
    key: 'maharashtra',
    href: '/maharashtra',
    labelEn: 'Maharashtra',
    labelMr: 'महाराष्ट्र',
    taglineEn: 'State governance, education, literature & rural affairs.',
    taglineMr: 'राज्य सरकारचे निर्णय, शिक्षण, साहित्य आणि ग्रामीण घडामोडी.',
  },
  {
    key: 'pune',
    href: '/pune',
    labelEn: 'Pune',
    labelMr: 'पुणे',
    taglineEn: 'Pune & Pimpri-Chinchwad civic news, protests, education & culture.',
    taglineMr: 'पुणे आणि पिंपरी-चिंचवडमधील नागरी प्रश्न, आंदोलने, शिक्षण व संस्कृती.',
  },
];

/**
 * ============================================================================
 * HOW TO ADD OR UPDATE DAILY NEWS
 * ============================================================================
 * 1. Put your article photo in `public/images/news/<filename>.jpg`.
 * 2. Copy one object below and place it at the top of `NEWS_ARTICLES`.
 * 3. Pick `desk`: 'international' | 'national' | 'maharashtra' | 'pune'.
 * 4. Fill Heading -> Subheading -> Photo -> Body paragraphs (EN and/or MR).
 * 5. Save and commit — it automatically updates `/news` and the desk page!
 * ============================================================================
 */
export const NEWS_ARTICLES: NewsArticle[] = [
  // =========================== INTERNATIONAL ===============================
  {
    id: 'intl-spacex-starship-v3-flight16',
    desk: 'international',
    featured: true,
    categoryEn: 'International Science & Space',
    categoryMr: 'आंतरराष्ट्रीय विज्ञान व अंतराळ',
    locationEn: 'Starbase, Texas / International',
    locationMr: 'स्टारबेस, टेक्सास / आंतरराष्ट्रीय',
    dateEn: 'December 23, 2026',
    dateMr: '२३ डिसेंबर २०२६',
    headingEn: 'SpaceX Successfully Launches Starship V3 on 16th Test Flight, Deploys Starlink Satellites and Recovers Booster',
    headingMr: 'स्पेसएक्सच्या ‘स्टारशिप व्ही-३’ चे १६ वे यशस्वी उड्डाण; स्टारलिंक उपग्रह प्रक्षेपित आणि बूस्टरची अचूक लँडिंग',
    subheadingEn: 'The world’s heaviest rocket reached orbit, deployed a batch of Starlink satellites, and executed a precision booster recovery at the launch pad.',
    subheadingMr: 'जगातील सर्वात शक्तिशाली रॉकेटने कक्षेत प्रवेश करत उपग्रह सोडले आणि लाँच पॅडवर बूस्टर सुरक्षित परत आणला.',
    photo: '/images/news/spacex_starship_v3.jpg',
    photoAltEn: 'SpaceX Starship rocket lifting off from the launch pad',
    photoAltMr: 'लाँच पॅडवरून उड्डाण करताना स्पेसएक्सचे स्टारशिप रॉकेट',
    photoCaptionEn: 'SpaceX Starship lifting off during test flight operations. (Wikimedia Commons)',
    photoCaptionMr: 'चाचणी उड्डाणादरम्यान स्पेसएक्सच्या स्टारशिपचे प्रक्षेपण. (सौजन्य : विकिमीडिया कॉमन्स)',
    bodyEn: [
      'In a major aerospace milestone, SpaceX successfully launched its upgraded Starship Version 3—the world’s heaviest and most powerful rocket—on its 16th integrated test flight from Starbase, Texas.',
      'The mission achieved orbit, deployed a batch of next-generation Starlink satellites, and executed a precision booster recovery back at the launch pad, underscoring rapid progress toward full orbital reusability.',
    ],
    bodyMr: [
      'अंतराळ क्षेत्रातील एका महत्त्वाच्या टप्प्यात, स्पेसएक्सने आपल्या अद्ययावत ‘स्टारशिप व्ही-३’ या जगातील सर्वात वजनदार आणि शक्तिशाली रॉकेटचे १६ वे एकात्मिक चाचणी उड्डाण टेक्सास येथील स्टारबेसमधून यशस्वीरीत्या पार पाडले.',
      'या मोहिमेदरम्यान रॉकेटने पृथ्वीच्या कक्षेत प्रवेश केला, स्टारलिंक उपग्रहांचा एक संच यशस्वीरीत्या प्रक्षेपित केला आणि सुपर हेवी बूस्टरला थेट लाँच पॅडवर अचूकपणे परत आणून पुनर्वापराच्या तंत्रज्ञानात मोठी झेप घेतली.',
    ],
  },

  {
    id: 'intl-china-mers-who-dec18',
    desk: 'international',
    featured: false,
    categoryEn: 'Global Health',
    categoryMr: 'जागतिक आरोग्य',
    locationEn: 'Urumqi / Geneva',
    locationMr: 'उरुमची / जिनिव्हा',
    dateEn: 'December 18, 2026',
    dateMr: '१८ डिसेंबर २०२६',
    headingEn: 'China Reports Three Confirmed MERS-CoV Cases in Urumqi; WHO Initiates Risk Assessment',
    headingMr: 'चीनमधील उरुमची येथे ‘मर्स-कोव्ह’चे तीन रुग्ण आढळले; जागतिक आरोग्य संघटनेकडून तपास सुरू',
    subheadingEn: 'Global health authorities launch contact tracing after patients showed no recent travel or camel exposure.',
    subheadingMr: 'रुग्णांचा प्रवास किंवा उंटांशी संपर्क नसल्याने आरोग्य यंत्रणांकडून संपर्कातील व्यक्तींचा शोध.',
    photo: '/images/news/intl_diplomacy_feature.jpg',
    photoAltEn: 'Global health and international monitoring',
    photoAltMr: 'जागतिक आरोग्य व आंतरराष्ट्रीय देखरेख',
    bodyEn: [
      'China’s National Disease Control and Prevention Administration notified the World Health Organization (WHO) of three laboratory-confirmed cases of Middle East Respiratory Syndrome Coronavirus (MERS-CoV) in Urumqi, Xinjiang, including one fatality.',
      'Because the patients had no recent international travel history or known contact with dromedaries, health authorities initiated rigorous contact tracing while the WHO continues evaluating global risk.',
    ],
    bodyMr: [
      'चीनच्या राष्ट्रीय रोग नियंत्रण प्रशासनाने शिनजियांगमधील उरुमची येथे ‘मर्स-कोव्ह’चे (MERS-CoV) तीन प्रयोगशाळा-पुष्टी झालेले रुग्ण आढळल्याची माहिती जागतिक आरोग्य संघटनेला (WHO) दिली असून, यापैकी एका रुग्णाचा मृत्यू झाला आहे.',
      'या रुग्णांनी अलीकडे कोणताही आंतरराष्ट्रीय प्रवास केला नसल्याने किंवा त्यांचा उंटांशी संपर्क नसल्याने आरोग्य यंत्रणांनी तातडीने संपर्क-शोध मोहीम सुरू केली आहे.',
    ],
  },

  {
    id: 'intl-gaza-un-winter-aid-dec15',
    desk: 'international',
    featured: false,
    categoryEn: 'Middle East & Humanitarian',
    categoryMr: 'मध्य पूर्व व मानवतावादी मदत',
    locationEn: 'Gaza / United Nations',
    locationMr: 'गाझा / संयुक्त राष्ट्र',
    dateEn: 'December 15, 2026',
    dateMr: '१५ डिसेंबर २०२६',
    headingEn: 'UN Appeals for $4.6 Billion in Emergency Aid as Winter Worsens Crisis in Gaza and West Bank',
    headingMr: 'हिवाळ्यामुळे गाझा व वेस्ट बँकमधील संकट गडद; संयुक्त राष्ट्रांचे ४.६ अब्ज डॉलरच्या मदतीचे आवाहन',
    subheadingEn: 'Humanitarian agencies warn of severe shortages of shelter, heating, and medical supplies.',
    subheadingMr: 'निवारा, उबदार साधने आणि वैद्यकीय पुरवठ्याच्या तीव्र टंचाईबाबत मदत संस्थांचा इशारा.',
    photo: '/images/news/intl_diplomacy_feature.jpg',
    photoAltEn: 'International diplomacy and humanitarian response',
    photoAltMr: 'आंतरराष्ट्रीय मुत्सद्देगिरी व मानवतावादी मदत',
    bodyEn: [
      'Entering the winter season, United Nations humanitarian coordinators warned that living conditions across Gaza and the West Bank are rapidly deteriorating, prompting an urgent appeal for $4.6 billion in international aid.',
      'Relief agencies stressed that immediate funding is critical to deliver winterized shelters, clean water, and emergency healthcare to displaced families.',
    ],
    bodyMr: [
      'हिवाळा सुरू होताच गाझा आणि वेस्ट बँकमधील मानवतावादी परिस्थिती झपाट्याने खालावत असल्याचा इशारा देत संयुक्त राष्ट्रांच्या मदत यंत्रणांनी ४.६ अब्ज डॉलरच्या तातडीच्या आंतरराष्ट्रीय मदतीचे आवाहन केले आहे.',
      'विस्थापित कुटुंबांसाठी तातडीने निवारा, स्वच्छ पाणी आणि वैद्यकीय सुविधा पोहोचवण्यासाठी निधीची नितांत गरज असल्याचे मदत संस्थांनी स्पष्ट केले.',
    ],
  },

  {
    id: 'intl-ukraine-dnipro-strikes-dec12',
    desk: 'international',
    featured: false,
    categoryEn: 'Europe & Conflict',
    categoryMr: 'युरोप व संघर्ष',
    locationEn: 'Kyiv / Dnipro, Ukraine',
    locationMr: 'कीव / नीप्रो, युक्रेन',
    dateEn: 'December 12, 2026',
    dateMr: '१२ डिसेंबर २०२६',
    headingEn: 'Long-Range Strikes Target Dnipro River Bridges in Ukraine; Eastern EU States Tighten Border Security',
    headingMr: 'युक्रेनमधील नीप्रो नदीवरील पुलांवर हल्ले; पूर्व युरोपीय देशांकडून सीमेवर कडक सुरक्षा',
    subheadingEn: 'Transit corridors in Kremenchuk and Zaporizhzhia face disruption amid heightened regional tensions.',
    subheadingMr: 'क्रेमेनचुक आणि झापोरिझ्झियामधील वाहतूक मार्गांवर परिणाम; प्रादेशिक तणाव कायम.',
    photo: '/images/Missle.jpg',
    photoAltEn: 'Conflict and infrastructure security alert',
    photoAltMr: 'संघर्ष आणि पायाभूत सुविधा सुरक्षा',
    bodyEn: [
      'Russian forces intensified long-range strikes targeting critical infrastructure and major bridges crossing the Dnipro River in Kremenchuk and Zaporizhzhia, disrupting civilian transit and supply routes.',
      'In response to ongoing security friction, eastern European Union nations including Estonia maintained strict border closures and heightened defensive postures.',
    ],
    bodyMr: [
      'रशियन सैन्याने युक्रेनमधील क्रेमेनचुक आणि झापोरिझ्झिया येथील नीप्रो नदीवरील प्रमुख पूल व पायाभूत सुविधांवर लांब पल्ल्याचे हल्ले तीव्र केले असून त्यामुळे नागरी व पुरवठा वाहतुकीवर मोठा परिणाम झाला आहे.',
      'या पार्श्वभूमीवर एस्टोनियासह पूर्व युरोपीय महासंघातील देशांनी सीमेवरील सुरक्षा अधिक कडक केली आहे.',
    ],
  },

  {
    id: 'intl-lebanon-beirut-protests-dec10',
    desk: 'international',
    featured: false,
    categoryEn: 'West Asia',
    categoryMr: 'पश्चिम आशिया',
    locationEn: 'Beirut, Lebanon',
    locationMr: 'बैरूत, लेबनॉन',
    dateEn: 'December 10, 2026',
    dateMr: '१० डिसेंबर २०२६',
    headingEn: 'Beirut Sees Protests Over Disarmament Push as Regional Friction Escalates Across Iraq and Gulf Waters',
    headingMr: 'लेबनॉनमध्ये निशस्त्रीकरणाच्या मुद्द्यावरून बैरूतमध्ये निदर्शने; इराक व आखाती क्षेत्रात तणाव',
    subheadingEn: 'Political standoff deepens in Lebanon while US airstrikes in Iraq heighten regional security alerts.',
    subheadingMr: 'लेबनॉनमधील राजकीय पेच वाढला; इराकमधील हवाई हल्ल्यांनंतर प्रादेशिक सुरक्षा यंत्रणा सतर्क.',
    photo: '/images/protest.jpg',
    photoAltEn: 'Public demonstrations in Beirut',
    photoAltMr: 'बैरूतमध्ये निदर्शने',
    bodyEn: [
      'Localized protests and rallies erupted in Beirut as the Lebanese government pressed forward with efforts to curb and disarm Hezbollah’s military infrastructure.',
      'Meanwhile, regional volatility escalated following reported US airstrikes in Iraq targeting Iran-backed groups, prompting heightened maritime vigilance in Iraqi territorial waters.',
    ],
    bodyMr: [
      'लेबनॉन सरकारने हिजबुल्लाहची लष्करी यंत्रणा मर्यादित व निशस्त्र करण्याचे प्रयत्न सुरू केल्यानंतर बैरूतमध्ये निदर्शने व मोर्चे काढण्यात आले.',
      'दरम्यान, इराकमधील इराण-समर्थित गटांवर झालेल्या हवाई हल्ल्यांनंतर आखाती सागरी क्षेत्रातही तणाव वाढला आहे.',
    ],
  },

  // ============================= NATIONAL ==================================
  {
    id: 'nat-india-global-trade-accords-2026',
    desk: 'national',
    featured: true,
    categoryEn: 'National Economy & Policy',
    categoryMr: 'राष्ट्रीय अर्थव्यवस्था व धोरण',
    locationEn: 'New Delhi',
    locationMr: 'नवी दिल्ली',
    dateEn: 'December 23, 2026',
    dateMr: '२३ डिसेंबर २०२६',
    headingEn: 'Landmark Trade Accords With US, Canada and EU Open Nearly Half of Global GDP to Indian Commerce',
    headingMr: 'अमेरिका, कॅनडा व युरोपीय महासंघासोबतच्या ऐतिहासिक व्यापार करारांमुळे जागतिक जीडीपीचा निम्मा हिस्सा भारतीय उद्योगांसाठी खुला',
    subheadingEn: 'Parliament Winter Session also sees key financial reforms including the Banking Corporate Governance Reforms Bill, 2026.',
    subheadingMr: 'संसदेच्या हिवाळी अधिवेशनात ‘बँकिंग कॉर्पोरेट गव्हर्नन्स रिफॉर्म्स बिल, २०२६’ सह महत्त्वाची आर्थिक विधेयके सादर.',
    photo: '/images/news/nat_parliament_trade.jpg',
    photoAltEn: 'Parliament House in New Delhi',
    photoAltMr: 'नवी दिल्ली येथील संसद भवन',
    photoCaptionEn: 'Parliament House, New Delhi, where key economic and governance bills were tabled during the Winter Session.',
    photoCaptionMr: 'नवी दिल्ली येथील संसद भवन; हिवाळी अधिवेशनात महत्त्वाची आर्थिक विधेयके सादर करण्यात आली.',
    bodyEn: [
      'Prime Minister Narendra Modi and senior cabinet ministers highlighted that India’s recent landmark economic agreements—including a bilateral trade deal with the United States, a Comprehensive Economic Partnership with Canada, and the final legal framework of the India-EU Free Trade Agreement—effectively open up 45% to 50% of global GDP to Indian commerce and talent.',
      'Meanwhile, the ongoing Winter Session of Parliament has witnessed brisk legislative activity alongside sharp debates, with the government introducing the Banking Corporate Governance Reforms Bill, 2026 to strengthen institutional oversight.',
    ],
    bodyMr: [
      'भारताने अमेरिकेसोबतचा द्विपक्षीय व्यापार करार, कॅनडासोबतची व्यापक आर्थिक भागीदारी आणि भारत-युरोपीय महासंघ मुक्त व्यापार कराराचा अंतिम कायदेशीर मसुदा पूर्ण केल्यामुळे जागतिक जीडीपीचा सुमारे ४५ ते ५० टक्के हिस्सा भारतीय व्यापार व कौशल्यासाठी खुला झाला असल्याचे पंतप्रधान नरेंद्र मोदी व केंद्रीय मंत्र्यांनी नमूद केले.',
      'दरम्यान, संसदेच्या सुरू असलेल्या हिवाळी अधिवेशनात कामकाजाला वेग आला असून, बँकिंग क्षेत्रातील प्रशासन अधिक बळकट करण्यासाठी सरकारने ‘बँकिंग कॉर्पोरेट गव्हर्नन्स रिफॉर्म्स बिल, २०२६’ सादर केले आहे.',
    ],
  },

  {
    id: 'nat-chinakuri-mine-rescue-dec19',
    desk: 'national',
    featured: false,
    categoryEn: 'National',
    categoryMr: 'राष्ट्रीय',
    locationEn: 'Asansol, West Bengal',
    locationMr: 'आसनसोल, पश्चिम बंगाल',
    dateEn: 'December 19, 2026',
    dateMr: '१९ डिसेंबर २०२६',
    headingEn: 'Multi-Agency Rescue Operations Underway After Chinakuri Coal Mine Blast and Flooding in West Bengal',
    headingMr: 'पश्चिम बंगालमधील चिनाकुरी कोळसा खाण दुर्घटनेनंतर युद्धपातळीवर बचावकार्य; एनडीआरएफ व नौदलाचे पथक घटनास्थळी',
    subheadingEn: 'NDRF, Coal India, and former Navy divers battle underground waterlogging to reach trapped miners.',
    subheadingMr: 'खाणीतील पाणी व ढिगारा उपसण्यासाठी विविध यंत्रणांचे शर्थीचे प्रयत्न; राहुल गांधींनी घेतली कुटुंबीयांची भेट.',
    photo: '/images/news/nat_parliament_trade.jpg',
    photoAltEn: 'National rescue and parliamentary response',
    photoAltMr: 'राष्ट्रीय बचावकार्य व संसदीय दखल',
    bodyEn: [
      'Rescue operations at the flooded Chinakuri coal mine in Asansol, West Bengal, drew intense national attention after an underground blast and heavy waterlogging trapped several miners.',
      'Multi-agency teams comprising the NDRF, Coal India specialists, and former Navy divers worked round the clock to pump out water, while Leader of Opposition Rahul Gandhi visited the site to meet affected families.',
    ],
    bodyMr: [
      'पश्चिम बंगालमधील आसनसोल येथील चिनाकुरी कोळसा खाणीत झालेल्या स्फोटानंतर पाणी शिरल्याने अनेक कामगार अडकले असून, त्यांना वाचवण्यासाठी युद्धपातळीवर मोहीम राबवली जात आहे.',
      'एनडीआरएफ, कोल इंडियाचे तज्ज्ञ आणि माजी नौदल पाणबुडे अहोरात्र प्रयत्न करत आहेत. विरोधी पक्षनेते राहुल गांधी यांनीही पीडित कुटुंबीयांची भेट घेऊन सांत्वन केले.',
    ],
  },

  {
    id: 'nat-delhi-fog-aqi-cctv-dec17',
    desk: 'national',
    featured: false,
    categoryEn: 'National Capital',
    categoryMr: 'नवी दिल्ली',
    locationEn: 'New Delhi',
    locationMr: 'नवी दिल्ली',
    dateEn: 'December 17, 2026',
    dateMr: '१७ डिसेंबर २०२६',
    headingEn: 'Dense Fog Disrupts Delhi Flights Amid Cold Wave; Police Announce 5,100+ CCTV Cameras for Public Parks',
    headingMr: 'दाट धुक्यामुळे दिल्ली विमानतळावरील उड्डाणांवर परिणाम; महिलांच्या सुरक्षेसाठी ५,१०० हून अधिक सीसीटीव्ही बसवणार',
    subheadingEn: 'Delhi’s AQI remains in the "very poor" category as authorities step up winter advisories and urban security.',
    subheadingMr: 'प्रजासत्ताक दिनापूर्वी राजधानीतील उद्यानांमध्ये सुरक्षा वाढवण्याचा दिल्ली पोलिसांचा निर्णय.',
    photo: '/images/news/nat_parliament_trade.jpg',
    photoAltEn: 'New Delhi winter fog and civic security',
    photoAltMr: 'नवी दिल्लीतील हिवाळी धुके व सुरक्षा',
    bodyEn: [
      'Intense cold waves and dense morning fog across northern India sharply reduced visibility at Indira Gandhi International (IGI) Airport, triggering flight delays and travel advisories while Delhi’s Air Quality Index (AQI) hovered in the "very poor" zone.',
      'Separately, acting on Union Home Ministry directives to bolster women’s safety, Delhi Police announced plans to install over 5,100 CCTV cameras across public parks ahead of Republic Day.',
    ],
    bodyMr: [
      'उत्तर भारतातील कडाक्याची थंडी आणि दाट धुक्यामुळे दिल्लीच्या इंदिरा गांधी आंतरराष्ट्रीय विमानतळावर दृश्यमानता कमी होऊन अनेक उड्डाणे विस्कळीत झाली, तर हवेचा गुणवत्ता निर्देशांक (AQI) ‘अतिशय खराब’ श्रेणीत राहिला.',
      'दरम्यान, महिलांच्या सुरक्षेसाठी प्रजासत्ताक दिनापूर्वी दिल्लीतील सार्वजनिक उद्यानांमध्ये ५,१०० हून अधिक सीसीटीव्ही कॅमेरे बसवण्याची घोषणा दिल्ली पोलिसांनी केली आहे.',
    ],
  },

  {
    id: 'nat-sc-delhi-voter-roll-dec14',
    desk: 'national',
    featured: false,
    categoryEn: 'Judiciary & Elections',
    categoryMr: 'न्यायालय व निवडणूक',
    locationEn: 'New Delhi',
    locationMr: 'नवी दिल्ली',
    dateEn: 'December 14, 2026',
    dateMr: '१४ डिसेंबर २०२६',
    headingEn: 'Supreme Court Extends Delhi Voter Roll Rectification Deadline Until December 31',
    headingMr: 'दिल्ली मतदार यादी दुरुस्तीची मुदत सर्वोच्च न्यायालयाकडून ३१ डिसेंबरपर्यंत वाढवली',
    subheadingEn: 'Apex court ensures eligible citizens left out of draft rolls get adequate time to submit forms.',
    subheadingMr: 'पात्र मतदार मतदानापासून वंचित राहू नयेत यासाठी न्यायालयाचा महत्त्वाचा निर्णय.',
    photo: '/images/news/nat_parliament_trade.jpg',
    photoAltEn: 'Supreme Court and electoral roll update in New Delhi',
    photoAltMr: 'नवी दिल्लीतील सर्वोच्च न्यायालय व मतदार यादी',
    bodyEn: [
      'The Supreme Court extended the deadline until December 31 for citizens omitted from Delhi’s draft electoral rolls to file rectification and registration applications.',
      'The bench observed that logistical constraints must not deprive any eligible voter of their constitutional right to vote.',
    ],
    bodyMr: [
      'दिल्लीच्या मसुदा मतदार यादीतून नावे वगळलेल्या नागरिकांना दुरुस्ती व नोंदणी अर्ज सादर करण्याची मुदत सर्वोच्च न्यायालयाने ३१ डिसेंबरपर्यंत वाढवली आहे.',
      'तांत्रिक किंवा प्रशासकीय अडचणींमुळे कोणताही पात्र नागरिक मतदानाच्या अधिकारापासून वंचित राहू नये, असे न्यायालयाने स्पष्ट केले.',
    ],
  },

  {
    id: 'nat-india-q2-gdp-79-dec04',
    desk: 'national',
    featured: false,
    categoryEn: 'Economy',
    categoryMr: 'अर्थव्यवस्था',
    locationEn: 'New Delhi',
    locationMr: 'नवी दिल्ली',
    dateEn: 'December 4, 2026',
    dateMr: '४ डिसेंबर २०२६',
    headingEn: 'Manufacturing and Utilities Propel India’s Q2 GDP Growth to 7.9%',
    headingMr: 'उत्पादन आणि वीज-पाणीपुरवठा क्षेत्राच्या जोरावर भारताचा दुसऱ्या तिमाहीतील जीडीपी विकासदर ७.९ टक्क्यांवर',
    subheadingEn: 'Industrial output hits multi-year high as domestic demand remains resilient.',
    subheadingMr: 'औद्योगिक उत्पादन निर्देशांकात मोठी वाढ; देशांतर्गत मागणी भक्कम.',
    photo: '/images/news/nat_parliament_trade.jpg',
    photoAltEn: 'Indian economy and Parliament New Delhi',
    photoAltMr: 'भारतीय अर्थव्यवस्था व संसद भवन',
    bodyEn: [
      'Official economic data released in early December showed India’s GDP expanding at 7.9% in the July–September quarter, driven by strong performance in manufacturing and utility services.',
      'The Index of Industrial Production (IIP) also recorded a multi-year high, reinforcing confidence in India’s domestic growth momentum.',
    ],
    bodyMr: [
      'डिसेंबरच्या सुरुवातीला जाहीर झालेल्या अधिकृत आकडेवारीनुसार, जुलै–सप्टेंबर या तिमाहीत भारताचा जीडीपी विकासदर ७.९ टक्क्यांवर पोहोचला आहे. उत्पादन आणि मूलभूत सेवा क्षेत्राची कामगिरी यात निर्णायक ठरली.',
      'औद्योगिक उत्पादन निर्देशांकानेही (IIP) अनेक वर्षांतील उच्चांक गाठला असून देशांतर्गत अर्थव्यवस्था भक्कम असल्याचे दिसून आले आहे.',
    ],
  },

  {
    id: 'nat-sonam-wangchuk-ends-fast',
    desk: 'national',
    featured: true,
    categoryEn: 'National',
    categoryMr: 'राष्ट्रीय',
    locationEn: 'New Delhi / Gurugram',
    locationMr: 'नवी दिल्ली / गुरगाव',
    dateEn: 'Mid-August 2026',
    dateMr: 'ऑगस्ट २०२६',
    headingEn: 'Sonam Wangchuk Ends 26-Day Fast After Written Assurances on Parliamentary Debate and Compensation',
    headingMr: 'संसदेत चर्चा आणि भरपाईच्या लेखी आश्वासनानंतर सोनम वांगचुक यांनी २६ दिवसांचे उपोषण सोडले',
    subheadingEn: 'Written commitments on three core demands followed tough negotiations with the Centre.',
    subheadingMr: 'केंद्र सरकारसोबतच्या वाटाघाटींनंतर ३ प्रमुख मागण्यांवर लेखी आश्वासन.',
    photo: '/images/fastbreak.png',
    photoAltEn: 'Sonam Wangchuk ending his fast',
    photoAltMr: 'सोनम वांगचुक उपोषण सोडताना',
    bodyEn: [
      'Prominent activist Sonam Wangchuk, who had been on an indefinite hunger strike for 26 days in support of the student movement led by the Cockroach Janata Party (CJP), called off his fast after receiving written assurances from the Central Government following protracted and tough negotiations.',
      'Wangchuk broke his fast late Thursday at Medanta Hospital in Gurugram in the presence of Union Ministers J. P. Nadda and Jitendra Singh, who handed over written commitments addressing three key demands: no criminal cases against peaceful student protesters at Jantar Mantar and the July 20 Parliament March, a detailed parliamentary debate on curbing paper leaks and reforming examination processes, and positive consideration of financial compensation for families of students who died by suicide following recent NEET paper leaks.',
      'Wangchuk stated he would have continued fasting had the government not given written assurances, noting that 65 MPs across parties had urged him to end the fast and pledged to raise NEET reform in Parliament.',
    ],
    bodyMr: [
      'कॉकरोच जनता पार्टीच्या (CJP) नेतृत्वाखालील विद्यार्थी आंदोलनाला पाठिंबा दर्शवण्यासाठी २६ दिवस उपोषणाला बसलेले प्रसिद्ध सामाजिक कार्यकर्ते सोनम वांगचुक यांनी अखेर केंद्र सरकारच्या लेखी आश्वासनानंतर आपले उपोषण मागे घेतले आहे.',
      'गुरगाव येथील मेदांता रुग्णालयात केंद्रीय मंत्री जे. पी. नड्डा आणि जितेंद्र सिंह यांच्या उपस्थितीत वांगचुक यांनी उपोषण सोडले. जंतरमंतर व २० जुलैच्या संसद मार्चमध्ये सहभागी विद्यार्थ्यांवर गुन्हे दाखल न करणे, पेपरफुटी रोखण्यासाठी संसदेत सविस्तर चर्चा आणि NEET पेपरफुटीमुळे आत्महत्या केलेल्या विद्यार्थ्यांच्या कुटुंबांना आर्थिक भरपाई या तीन प्रमुख मागण्यांवर लेखी आश्वासन देण्यात आले.',
      'जर सरकारकडून लेखी आश्वासन मिळाले नसते तर त्यांनी आपले उपोषण पुढेही चालू ठेवले असते, असे वांगचुक यांनी सांगितले. उपोषणादरम्यान विविध पक्षांच्या ६५ खासदारांनी त्यांना उपोषण मागे घेण्याची विनंती केली होती.',
    ],
  },
  {
    id: 'nat-drdo-kusha-sam',
    desk: 'national',
    categoryEn: 'Defence',
    categoryMr: 'संरक्षण',
    locationEn: 'New Delhi / Odisha Coast',
    locationMr: 'नवी दिल्ली / ओडिशा किनारा',
    dateEn: 'August 2026',
    dateMr: 'ऑगस्ट २०२६',
    headingEn: "DRDO Conducts Successful Maiden Flight Test of 'Kusha' Surface-to-Air Missile",
    headingMr: "DRDO कडून 'कुश' (Kusha) जमिनीवरून हवेत मार करणाऱ्या क्षेपणास्त्राची पहिली यशस्वी उड्डाण चाचणी",
    subheadingEn: 'Tested off the Odisha coast, the long-range air defence system is capable of intercepting hostile fighter aircraft, missiles, and drones.',
    subheadingMr: 'ओडिशाच्या किनाऱ्यावरून चाचणी यशस्वी; शत्रूची लढाऊ विमाने, क्षेपणास्त्रे आणि ड्रोन नष्ट करण्यात सक्षम.',
    photo: '/images/Missle.jpg',
    photoAltEn: 'DRDO Kusha missile test',
    photoAltMr: 'DRDO कुश क्षेपणास्त्र चाचणी',
    bodyEn: [
      "The Defence Research and Development Organisation (DRDO) successfully carried out the first flight test of the long-range 'Kusha' Surface-to-Air Missile (SAM) system from Dr. APJ Abdul Kalam Island off the coast of Odisha.",
      'According to the Ministry of Defence, the trial engaged a simulated high-speed, high-altitude aerial threat, which the missile system intercepted cleanly. The Kusha system is engineered to neutralize fighter jets, cruise missiles, unmanned aerial vehicles (drones), and larger enemy aircraft across extended ranges and altitudes.',
      'Defence Minister Rajnath Singh congratulated DRDO and partner teams on the milestone, calling it a major step forward for indigenous air defence that reduces reliance on foreign imports and strengthens national security.',
    ],
    bodyMr: [
      "संरक्षण संशोधन आणि विकास संस्थेने (DRDO) ओडिशाच्या किनाऱ्यावरील डॉ. एपीजे अब्दुल कलाम बेटावरून लांब पल्ल्याच्या 'कुश' (Kusha) जमिनीवरून हवेत मार करणाऱ्या क्षेपणास्त्राची पहिली उड्डाण चाचणी यशस्वीपणे पार पाडली.",
      "संरक्षण मंत्रालयाने दिलेल्या माहितीनुसार, ही चाचणी उच्च-वेग आणि जास्त उंचीवरील आभासी लक्ष्याचा वेध घेऊन यशस्वीरीत्या पार पडली. 'कुश' क्षेपणास्त्र प्रणाली लढाऊ विमाने, क्षेपणास्त्रे, ड्रोन आणि शत्रूची मोठी विमाने नष्ट करण्यास सक्षम आहे.",
      'संरक्षण मंत्री राजनाथ सिंह यांनी या यशाबद्दल DRDO चे अभिनंदन करत देशाची हवाई संरक्षण क्षमता अधिक मजबूत झाल्याचा विश्वास व्यक्त केला.',
    ],
  },
  {
    id: 'nat-utu-paper-leak',
    desk: 'national',
    categoryEn: 'Higher Education',
    categoryMr: 'उच्च शिक्षण',
    locationEn: 'Dehradun',
    locationMr: 'डेहराडून',
    dateEn: 'Early August 2026',
    dateMr: 'ऑगस्ट २०२६',
    headingEn: 'Uttarakhand Technical University Cancels Two Exams Following Alleged Paper Leak',
    headingMr: 'आणखी एक पेपरफुटी: उत्तराखंड टेक्निकल युनिव्हर्सिटीच्या २ परीक्षा रद्द',
    subheadingEn: 'An external paper setter allegedly shared verbatim exam questions with students via internal portals and WhatsApp prior to the test.',
    subheadingMr: 'बाहेरील पेपर सेटरने परीक्षेपूर्वीच संस्थेच्या अंतर्गत पोर्टल आणि व्हॉट्सअॅपद्वारे विद्यार्थ्यांसोबत हुबेहूब प्रश्न शेअर केल्याचा आरोप.',
    photo: '/images/UTU.jpg',
    photoAltEn: 'Uttarakhand Technical University campus',
    photoAltMr: 'उत्तराखंड टेक्निकल युनिव्हर्सिटी परिसर',
    bodyEn: [
      'Veer Madho Singh Bhandari Uttarakhand Technical University in Dehradun cancelled two ongoing semester examinations after an internal probe found that an external paper setter had allegedly leaked identical questions beforehand, affecting students across 12 affiliated institutes.',
      'Controller of Examinations Dr. V. K. Patel confirmed complaints regarding Machine Learning for Internet of Things, and investigations also flagged a suspected leak in Electromagnetic Field Theory prepared by the same faculty member.',
      'The external paper setter was dismissed from Shivalik College of Engineering — after reportedly sharing around 50 verbatim questions in a WhatsApp group — and suspended from all university examination duties for seven years.',
    ],
    bodyMr: [
      'एका बाहेरील पेपर सेटरने कथितरित्या पेपर फोडल्याचा प्रकार उघडकीस आल्यानंतर, वीर माधो सिंग भंडारी उत्तराखंड तंत्रज्ञान विद्यापीठाने चालू सत्रातील दोन परीक्षा रद्द केल्या आहेत. या निर्णयाचा फटका १२ संलग्न संस्थांच्या विद्यार्थ्यांना बसला.',
      "परीक्षा नियंत्रक डॉ. व्ही. के. पटेल यांनी सांगितले की, 'मशीन लर्निंग फॉर इंटरनेट ऑफ थिंग्ज' आणि 'इलेक्ट्रोमॅग्नेटिक फील्ड थेअरी' या विषयांच्या प्रश्नपत्रिका फुटल्याचे चौकशीत आढळले.",
      'संबंधित प्राध्यापकावर सात वर्षांसाठी विद्यापीठाच्या सर्व परीक्षा कामांवरून बंदी घालण्यात आली असून त्यांची सेवा संपुष्टात आणण्यात आली आहे.',
    ],
  },
  {
    id: 'nat-cjp-sibal-probe',
    desk: 'national',
    categoryEn: 'Politics & Law',
    categoryMr: 'राजकारण व कायदा',
    locationEn: 'New Delhi',
    locationMr: 'नवी दिल्ली',
    dateEn: 'Early August 2026',
    dateMr: 'ऑगस्ट २०२६',
    headingEn: 'CJP Reiterates Four Key Demands as Kapil Sibal Seeks Independent Probe into Police Action',
    headingMr: 'CJP कडून ४ प्रमुख मागण्यांचा पुनरुच्चार; पोलिसांच्या कारवाईच्या स्वतंत्र चौकशीची कपिल सिब्बल यांची मागणी',
    subheadingEn: 'Opposition protests spread nationwide following detentions at Jantar Mantar, while senior advocate Kapil Sibal warns against disproportionate legal charges on peaceful students.',
    subheadingMr: 'जंतरमंतर आंदोलनानंतर देशभरात निदर्शने; शांततापूर्ण विद्यार्थ्यांवर बळाचा अतिवापर झाल्याचा आरोप करत स्वतंत्र चौकशीची मागणी.',
    photo: '/images/cjp_protest.png',
    photoAltEn: 'Jantar Mantar student demonstration',
    photoAltMr: 'जंतरमंतर विद्यार्थी आंदोलन',
    bodyEn: [
      'Ahead of the resolution of his fast, Sonam Wangchuk wrote to Union Ministers J. P. Nadda and Jitendra Singh demanding explicit guarantees against retaliatory legal action on protesting youth, noting that their only "offense" was speaking up for a fair and accountable education system.',
      'Meanwhile, the Cockroach Janata Party (CJP) reiterated four demands on X: (1) the resignation of Education Minister Dharmendra Pradhan, (2) ₹1 crore compensation for families of students who died by suicide after paper leaks, (3) zero legal action against peaceful protesters, and (4) prosecution of police officers responsible for excessive force.',
      'Senior advocate Kapil Sibal strongly condemned the alleged use of force on unarmed students and demanded an immediate independent inquiry into both the lathicharge and property damage during the march.',
    ],
    bodyMr: [
      'सोनम वांगचुक यांनी केंद्रीय मंत्री जे. पी. नड्डा आणि जितेंद्र सिंग यांना पत्र लिहून आंदोलनात सहभागी झालेल्या कोणत्याही तरुणावर सूडबुद्धीने कारवाई न करण्याची स्पष्ट हमी मागितली होती.',
      "दुसरीकडे, कॉकरोच जनता पार्टीने (CJP) 'X' वर चार मागण्या मांडल्या: १) शिक्षण मंत्री धर्मेंद्र प्रधान यांचा राजीनामा, २) आत्महत्या केलेल्या विद्यार्थ्यांच्या कुटुंबाला १ कोटी रुपयांची भरपाई, ३) शांततापूर्ण आंदोलकांवर कोणतीही कारवाई नको, आणि ४) दोषी पोलीस कर्मचाऱ्यांवर खटला.",
      'दरम्यान, ज्येष्ठ वकील कपिल सिब्बल यांनी निःशस्त्र विद्यार्थ्यांवर झालेल्या कथित लाठीचार्जचा तीव्र निषेध करत संपूर्ण प्रकरणाची त्वरित व स्वतंत्र चौकशी करण्याची मागणी केली आहे.',
    ],
  },

  // ============================ MAHARASHTRA ================================
  {
    id: 'mh-kopardi-hc-verdict-sc-appeal',
    desk: 'maharashtra',
    featured: true,
    categoryEn: 'Maharashtra & Law',
    categoryMr: 'महाराष्ट्र व कायदा',
    locationEn: 'Mumbai, Maharashtra',
    locationMr: 'मुंबई, महाराष्ट्र',
    dateEn: 'December 23, 2026',
    dateMr: '२३ डिसेंबर २०२६',
    headingEn: 'Kopardi Case: Bombay HC Commutes Death Sentences to 30 Years; Maharashtra Govt to Appeal in Supreme Court',
    headingMr: 'कोपर्डी प्रकरण : उच्च न्यायालयाकडून दोन दोषींची फाशी ३० वर्षांच्या कारावासात रूपांतरित; राज्य सरकार सर्वोच्च न्यायालयात दाद मागणार',
    subheadingEn: 'Chief Minister Devendra Fadnavis and Deputy CM Eknath Shinde announce the state will challenge the ruling to seek capital punishment.',
    subheadingMr: 'दोषींना फाशीचीच शिक्षा मिळावी यासाठी राज्य सरकार सर्वोच्च न्यायालयात अपील करणार असल्याचे मुख्यमंत्री व उपमुख्यमंत्र्यांनी स्पष्ट केले.',
    photo: '/images/news/mh_bombay_hc.jpg',
    photoAltEn: 'Bombay High Court building in Mumbai',
    photoAltMr: 'मुंबई उच्च न्यायालयाची इमारत',
    photoCaptionEn: 'The Bombay High Court in Mumbai, which commuted the sentences of two convicts in the 2016 Kopardi case.',
    photoCaptionMr: 'मुंबई उच्च न्यायालय; कोपर्डी प्रकरणातील निर्णयाविरोधात राज्य सरकार सर्वोच्च न्यायालयात जाणार आहे.',
    bodyEn: [
      'In a major legal development in Maharashtra, the Bombay High Court commuted the death sentences of the two surviving convicts in the 2016 Kopardi rape and murder case—Nitin Bhailume and Santosh Bhaval—to 30 years of imprisonment.',
      'The ruling sparked widespread anguish across the state. Chief Minister Devendra Fadnavis and Deputy Chief Minister Eknath Shinde announced that the Maharashtra government will challenge the High Court verdict in the Supreme Court to press for capital punishment.',
    ],
    bodyMr: [
      'राज्यात खळबळ उडवून देणाऱ्या २०१६ च्या कोपर्डी अत्याचार व हत्या प्रकरणात मुंबई उच्च न्यायालयाने दोन दोषी—नितीन भैलुमे आणि संतोष भवाळ—यांची फाशीची शिक्षा ३० वर्षांच्या कारावासात रूपांतरित केली आहे.',
      'या निर्णयामुळे राज्यभरात तीव्र प्रतिक्रिया उमटल्या असून, पीडित कुटुंबीयांना न्याय मिळवून देण्यासाठी आणि दोषींना फाशीचीच शिक्षा कायम ठेवण्यासाठी राज्य सरकार सर्वोच्च न्यायालयात अपील करणार असल्याची घोषणा मुख्यमंत्री देवेंद्र फडणवीस व उपमुख्यमंत्री एकनाथ शिंदे यांनी केली आहे.',
    ],
  },

  {
    id: 'mh-csm-fish-market-protest-dec21',
    desk: 'maharashtra',
    featured: false,
    categoryEn: 'Mumbai & Civic',
    categoryMr: 'मुंबई व नागरी',
    locationEn: 'Mumbai, Maharashtra',
    locationMr: 'मुंबई, महाराष्ट्र',
    dateEn: 'December 21, 2026',
    dateMr: '२१ डिसेंबर २०२६',
    headingEn: 'Koli Traders Protest BMC Sealing of CSM Fish Market; Mumbai Mayor Orders Gates Reopened',
    headingMr: 'सीएसएम मासळी बाजार सील केल्याने कोळी बांधवांचे आंदोलन; मुंबईच्या महापौरांकडून बाजारपेठ पुन्हा उघडण्याचे आदेश',
    subheadingEn: 'Sit-in protests erupt after December 20 relocation deadline before Mayor Ritu Tawde intervenes.',
    subheadingMr: 'स्थलांतरण मुदतीनंतर तणाव; महापौर रितू तावडे यांच्या हस्तक्षेपानंतर कोळी विक्रेत्यांना दिलासा.',
    photo: '/images/news/mh_bombay_hc.jpg',
    photoAltEn: 'Mumbai civic headquarters and fish market protest',
    photoAltMr: 'मुंबई नागरी प्रशासन व मासळी बाजार आंदोलन',
    bodyEn: [
      'A major standoff erupted in Mumbai after the BMC attempted to relocate fish traders from the Chhatrapati Shivaji Maharaj (Crawford) Fish Market following a December 20 deadline and locked the market gates.',
      'Koli community members and women traders staged sit-in protests demanding fair rehabilitation. Following intervention by cross-party corporators, Mumbai Mayor Ritu Tawde ordered the sealed gates reopened.',
    ],
    bodyMr: [
      'मुंबईतील छत्रपती शिवाजी महाराज (क्रॉफर्ड) मासळी बाजारातील विक्रेत्यांच्या स्थलांतरणाच्या मुद्द्यावरून महापालिकेने प्रवेशद्वार सील केल्यानंतर कोळी समाजाने तीव्र आंदोलन छेडले.',
      'महिला विक्रेत्यांनी ठिय्या आंदोलन केल्यानंतर सर्वपक्षीय नगरसेवकांनी यात हस्तक्षेप केला. अखेर मुंबईच्या महापौर रितू तावडे यांनी बाजाराचे सील उघडण्याचे आदेश दिले.',
    ],
  },

  {
    id: 'mh-jarange-patil-hunger-strike-dec18',
    desk: 'maharashtra',
    featured: false,
    categoryEn: 'Maharashtra Politics',
    categoryMr: 'महाराष्ट्र राजकारण',
    locationEn: 'Beed, Maharashtra',
    locationMr: 'बीड, महाराष्ट्र',
    dateEn: 'December 18, 2026',
    dateMr: '१८ डिसेंबर २०२६',
    headingEn: 'Manoj Jarange Patil’s Maratha Reservation Hunger Strike Enters Fifth Day in Beed',
    headingMr: 'मराठा आरक्षणासाठी मनोज जरांगे पाटील यांचे उपोषण पाचव्या दिवशी; प्रकृती खालावल्याने डॉक्टरांची चिंता',
    subheadingEn: 'Doctors urge medical intervention as supporters hold demonstrations across Beed and Marathwada.',
    subheadingMr: 'बीडसह राज्यभरात आंदोलकांची निदर्शने; वैद्यकीय पथकाकडून उपचारांची विनंती.',
    photo: '/images/protest.jpg',
    photoAltEn: 'Maratha reservation agitation in Maharashtra',
    photoAltMr: 'महाराष्ट्रातील मराठा आरक्षण आंदोलन',
    bodyEn: [
      'Maratha reservation activist Manoj Jarange Patil’s indefinite hunger strike in Beed district entered its fifth day, drawing widespread political attention across Maharashtra.',
      'With his health deteriorating, attending doctors urged immediate medical intervention even as supporters held demonstrations in several parts of Beed.',
    ],
    bodyMr: [
      'मराठा आरक्षणाच्या मागणीसाठी मनोज जरांगे पाटील यांनी बीड जिल्ह्यात सुरू केलेले बेमुदत उपोषण पाचव्या दिवशी पोहोचले असून राज्यभराचे लक्ष या आंदोलनाकडे लागले आहे.',
      'त्यांची प्रकृती खालावत असल्याने डॉक्टरांनी तातडीने वैद्यकीय उपचार घेण्याचे आवाहन केले आहे, तर समर्थकांनी विविध ठिकाणी निदर्शने केली.',
    ],
  },

  {
    id: 'mh-mahaparinirvan-din-70th-dec06',
    desk: 'maharashtra',
    featured: false,
    categoryEn: 'Maharashtra & Culture',
    categoryMr: 'महाराष्ट्र व संस्कृती',
    locationEn: 'Chaityabhoomi, Mumbai',
    locationMr: 'चैत्यभूमी, मुंबई',
    dateEn: 'December 6, 2026',
    dateMr: '६ डिसेंबर २०२६',
    headingEn: 'Lakhs Gather at Chaityabhoomi on 70th Mahaparinirvan Din to Pay Homage to Dr. B.R. Ambedkar',
    headingMr: '७० व्या महापरिनिर्वाण दिनानिमित्त चैत्यभूमीवर लाखोंचा जनसागर; भारतरत्न डॉ. बाबासाहेब आंबेडकरांना अभिवादन',
    subheadingEn: 'Central Railway and BEST run special trains and over 120 extra buses for pilgrims.',
    subheadingMr: 'अनुयायांच्या सोयीसाठी मध्य रेल्वेच्या विशेष गाड्या आणि बेस्टच्या १२० हून अधिक अतिरिक्त बसेस.',
    photo: '/images/news/mh_bombay_hc.jpg',
    photoAltEn: 'Mumbai homage on 70th Mahaparinirvan Din',
    photoAltMr: '७० व्या महापरिनिर्वाण दिनी मुंबईत अभिवादन',
    bodyEn: [
      'Lakhs of followers from across Maharashtra and India converged at Chaityabhoomi in Dadar, Mumbai, on December 6 to pay homage to Bharat Ratna Dr. B.R. Ambedkar on his 70th Mahaparinirvan Din.',
      'Central Railway operated special suburban and long-distance trains while BEST deployed over 120 extra buses to facilitate smooth movement of visitors.',
    ],
    bodyMr: [
      'भारतरत्न डॉ. बाबासाहेब आंबेडकर यांच्या ७० व्या महापरिनिर्वाण दिनानिमित्त ६ डिसेंबर रोजी मुंबईतील दादर येथील चैत्यभूमीवर राज्यभरातून आलेल्या लाखों अनुयायांनी अभिवादन केले.',
      'प्रवाशांच्या सोयीसाठी मध्य रेल्वेने विशेष गाड्या चालवल्या तसेच बेस्ट प्रशासनाने १२० हून अधिक अतिरिक्त बसेसची व्यवस्था केली होती.',
    ],
  },

  {
    id: 'mh-ai-training-teachers',
    desk: 'maharashtra',
    featured: true,
    categoryEn: 'Education',
    categoryMr: 'शिक्षण',
    locationEn: 'Pune, Maharashtra',
    locationMr: 'पुणे, महाराष्ट्र',
    dateEn: 'August 2026',
    dateMr: 'ऑगस्ट २०२६',
    headingEn: 'AI Training Made Mandatory for Class 1–12 Teachers Across Maharashtra',
    headingMr: 'महाराष्ट्रात इयत्ता १ ली ते १२ वी च्या शिक्षकांसाठी AI प्रशिक्षण अनिवार्य',
    subheadingEn: "Teachers must complete the four-hour 'AI Saathi' module on DIKSHA as part of annual professional development.",
    subheadingMr: "वार्षिक व्यावसायिक विकासाचा भाग म्हणून शिक्षकांना 'AI साथी' हा चार तासांचा कोर्स पूर्ण करणे बंधनकारक.",
    bodyEn: [
      "Maharashtra's State Council of Educational Research and Training (SCERT) has made Artificial Intelligence (AI) training mandatory for all school teachers teaching Classes 1 to 12 across the state.",
      "Titled 'AI Saathi' and hosted on the Centre's DIKSHA portal, the four-hour online module was developed in collaboration with the Kotak Education Foundation, according to a circular issued by SCERT Director Dr. Hemant Vasekar.",
      'Aligned with the National Education Policy (NEP) 2020 requirement of 50 hours of annual professional development, the module covers AI and machine learning fundamentals, classroom lesson planning, assessment tools, administrative workflows, and responsible, ethical AI usage in schools.',
    ],
    bodyMr: [
      'महाराष्ट्रातील इयत्ता १ ली ते १२ वी पर्यंतच्या विद्यार्थ्यांना शिकवणाऱ्या सर्व शिक्षकांसाठी आता कृत्रिम बुद्धिमत्ता (AI) विषयातील प्रशिक्षण अनिवार्य करण्यात आले आहे. राज्य शैक्षणिक संशोधन व प्रशिक्षण परिषदेने (SCERT) हा नवीन उपक्रम सुरू केला आहे.',
      "केंद्र सरकारच्या 'दीक्षा' (DIKSHA) पोर्टलवर 'AI साथी' नावाचा हा चार तासांचा ऑनलाइन कोर्स कोटक एज्युकेशन फाउंडेशनच्या सहकार्याने विकसित करण्यात आला असल्याचे SCERT चे संचालक डॉ. हेमंत वसेकर यांनी सांगितले.",
      'राष्ट्रीय शैक्षणिक धोरण (NEP) २०२० च्या ५० तासांच्या वार्षिक प्रशिक्षणात हा कोर्स समाविष्ट असून, यामध्ये AI व मशीन लर्निंगची मूलभूत माहिती, पाठ नियोजन, मूल्यमापन आणि नैतिक वापराचे मार्गदर्शन केले जाणार आहे.',
    ],
  },
  {
    id: 'mh-warkari-sahitya-award',
    desk: 'maharashtra',
    categoryEn: 'Literature & Culture',
    categoryMr: 'साहित्य व संस्कृती',
    locationEn: 'Pune, Maharashtra',
    locationMr: 'पुणे, महाराष्ट्र',
    dateEn: 'December 7, 2026',
    dateMr: '७ डिसेंबर २०२६',
    headingEn: 'Warkari Biography ‘Uttarpanthiche Kapadi’ Receives Maharashtra Granthottejak Sanstha Award',
    headingMr: 'वारकरी साहित्यकृतीला महाराष्ट्र ग्रंथोत्तेजक संस्थेचा प्रतिष्ठेचा पुरस्कार प्रदान',
    subheadingEn: 'HBP Acharya Shrisandeep Maharaj honoured at SM Joshi Hall during the institution’s 132nd foundation anniversary.',
    subheadingMr: '‘उत्तरपंथीचे कापडी’ या चरित्रग्रंथासाठी हभप आचार्य श्रीसंदीप महाराजांना ‘श्रीधर पुरुषोत्तम मराठे’ पुरस्कार प्रदान.',
    photo: '/images/news/warkari_award.jpg',
    photoAltEn: 'Maharashtra Granthottejak Sanstha award ceremony honouring Acharya Shrisandeep Maharaj',
    photoAltMr: 'महाराष्ट्र ग्रंथोत्तेजक संस्थेतर्फे हभप आचार्य श्रीसंदीप महाराजांचा गौरव',
    bodyEn: [
      'Maharashtra Granthottejak Sanstha’s prestigious Shridhar Purushottam Marathe Award was conferred upon HBP Acharya Shrisandeep Maharaj for his researched Warkari biography “Uttarpanthiche Kapadi” during the institution’s 132nd foundation anniversary in Pune.',
      'Based on the life and spiritual sadhana of his guru Shri Anap Maharaj, the work compiles memories and references gathered from nearly 300 individuals.',
    ],
    bodyMr: [
      'वारकरी संप्रदायातील संतपरंपरा आणि गुरु-शिष्य परंपरेचे दस्तऐवजीकरण करणाऱ्या ‘उत्तरपंथीचे कापडी’ या चरित्रग्रंथासाठी हभप आचार्य श्रीसंदीप महाराज यांना महाराष्ट्र ग्रंथोत्तेजक संस्थेचा प्रतिष्ठेचा ‘श्रीधर पुरुषोत्तम मराठे’ पुरस्कार गो. बं. देगलूरकर, अविनाश धर्माधिकारी, डॉ. राजेंद्र शेंडे व डॉ. सागर देशपांडे यांच्या हस्ते प्रदान करण्यात आला.',
      'हा चरित्रग्रंथ श्रीसंदीप महाराज यांचे गुरु श्रीअनाप महाराज यांच्या जीवनकार्यावर आधारित असून त्यासाठी सुमारे ३०० व्यक्तींशी संवाद साधून संदर्भ संकलित केले आहेत.',
    ],
  },

  // ============================== PUNE =====================================
  {
    id: 'pune-peshwa-water-channel-metro-redesign',
    desk: 'pune',
    featured: true,
    categoryEn: 'Pune Civic & Heritage',
    categoryMr: 'पुणे नागरी व वारसा',
    locationEn: 'Satara Road, Pune',
    locationMr: 'सातारा रोड, पुणे',
    dateEn: 'December 23, 2026',
    dateMr: '२३ डिसेंबर २०२६',
    headingEn: 'Peshwa-Era Water Channel Found During Metro Piling on Satara Road; Bibwewadi Station Entry to Be Redesigned',
    headingMr: 'सातारा रोडवर मेट्रोच्या कामादरम्यान पेशवेकालीन जलवाहिनी आढळली; बिबवेवाडी स्थानकाच्या आराखड्यात बदल करण्याचे निर्देश',
    subheadingEn: 'Pune Mayor halts piling at the spot to protect the 18th-century stone aqueduct built during Nanasaheb Peshwa’s reign.',
    subheadingMr: 'नानासाहेब पेशवे यांच्या काळातील ऐतिहासिक दगडी नळयोजनेचे जतन करण्यासाठी महापौरांकडून काम तात्पुरते थांबवण्याचे आदेश.',
    photo: '/images/news/pune_metro_heritage.jpg',
    photoAltEn: 'Pune Metro train and elevated station',
    photoAltMr: 'पुणे मेट्रो रेल्वे व स्थानक',
    photoCaptionEn: 'Pune Metro corridor; the Bibwewadi station entry/exit will be redesigned to preserve the Peshwa-era aqueduct.',
    photoCaptionMr: 'पुणे मेट्रो प्रकल्प; पेशवेकालीन जलवाहिनीच्या जतनासाठी बिबवेवाडी स्थानकाच्या प्रवेशमार्गात बदल केला जाणार आहे.',
    bodyEn: [
      'A historic underground stone water channel dating back to the Peshwa era (around 1749–50, built during Nanasaheb Peshwa’s reign) was encountered during Metro piling work on Satara Road near Mudra Society in Pune.',
      'Following an on-site inspection, Pune’s Mayor ordered a temporary halt to piling at that exact spot and directed Metro authorities to redesign the entry and exit of the planned Bibwewadi Metro station so the 18th-century heritage aqueduct remains undisturbed.',
    ],
    bodyMr: [
      'पुण्यातील सातारा रोडवर मुद्रा सोसायटीजवळ मेट्रोच्या पायलिंगचे काम सुरू असताना सुमारे १७४९–५० मधील नानासाहेब पेशवे यांच्या काळातील ऐतिहासिक भूमिगत दगडी जलवाहिनी आढळून आली आहे.',
      'पुण्याच्या महापौरांनी घटनास्थळाची पाहणी करून संबंधित ठिकाणचे काम तात्पुरते थांबवण्याचे आदेश दिले तसेच या ऐतिहासिक वारसा वास्तूला कोणताही धक्का न लावता प्रस्तावित बिबवेवाडी मेट्रो स्थानकाच्या प्रवेश व निर्गमन मार्गाचा आराखडा बदलण्याचे निर्देश दिले आहेत.',
    ],
  },

  {
    id: 'pune-acb-pmc-raid-dec19',
    desk: 'pune',
    featured: false,
    categoryEn: 'Pune Civic & Crime',
    categoryMr: 'पुणे नागरी व गुन्हे',
    locationEn: 'Pune',
    locationMr: 'पुणे',
    dateEn: 'December 19, 2026',
    dateMr: '१९ डिसेंबर २०२६',
    headingEn: 'ACB Traps Three PMC Town Planning Employees Taking ₹50,000 Bribe for Building File',
    headingMr: 'बांधकाम परवानगीच्या फाईलसाठी ५० हजारांची लाच घेताना महापालिकेचे तीन कर्मचारी एसीबीच्या जाळ्यात',
    subheadingEn: 'Follow-up searches reveal disproportionate assets; strict departmental action initiated.',
    subheadingMr: 'लाचलुचपत प्रतिबंधक विभागाच्या कारवाईत अपसंपदाही उघड; तिघांवर कठोर कारवाई.',
    photo: '/images/news/pune_metro_heritage.jpg',
    photoAltEn: 'Pune civic administration and urban development',
    photoAltMr: 'पुणे महानगरपालिका प्रशासन व नागरी विकास',
    bodyEn: [
      'The Anti-Corruption Bureau (ACB) arrested three employees of the Pune Municipal Corporation (PMC) town planning department after catching them red-handed demanding a ₹50,000 bribe to clear a construction permission file.',
      'Subsequent searches uncovered disproportionate assets, prompting calls for stricter transparency in civic building approvals.',
    ],
    bodyMr: [
      'बांधकाम परवानगीची फाईल मंजूर करण्यासाठी ५० हजार रुपयांची लाच मागताना पुणे महानगरपालिकेच्या नगररचना विभागातील तीन कर्मचाऱ्यांना लाचलुचपत प्रतिबंधक विभागाने (ACB) रंगेहात पकडले.',
      'पुढील झडतीमध्ये त्यांच्याकडे बेहिशेबी मालमत्ता आढळून आल्याने महापालिका प्रशासनात खळबळ उडाली आहे.',
    ],
  },

  {
    id: 'pune-aissms-stabbing-dec16',
    desk: 'pune',
    featured: false,
    categoryEn: 'Pune Crime',
    categoryMr: 'पुणे गुन्हे',
    locationEn: 'Shivajinagar, Pune',
    locationMr: 'शिवाजीनगर, पुणे',
    dateEn: 'December 16, 2026',
    dateMr: '१६ डिसेंबर २०२६',
    headingEn: '17-Year-Old Boy Stabbed Outside AISSMS College Over Old Rivalry; Police Launch Manhunt',
    headingMr: 'जुना वाद उफाळल्याने एआयएसएसएमएस महाविद्यालयाबाहेर १७ वर्षीय मुलावर चाकूहल्ला; पोलिसांकडून शोध सुरू',
    subheadingEn: 'Victim reported in stable condition as special police teams trace the minor accused.',
    subheadingMr: 'जखमी विद्यार्थ्याची प्रकृती स्थिर; अल्पवयीन हल्लेखोराचा पोलिसांकडून कसून शोध.',
    photo: '/images/puneprotest.png',
    photoAltEn: 'Pune city street and law enforcement alert',
    photoAltMr: 'पुणे शहर व पोलीस बंदोबस्त',
    bodyEn: [
      'A 17-year-old boy was injured after being stabbed outside AISSMS College in Pune following a dispute linked to an old rivalry.',
      'Police said the victim is in stable condition and special teams have been formed to apprehend the minor suspect, a former student who fled the scene.',
    ],
    bodyMr: [
      'पुण्यातील एआयएसएसएमएस (AISSMS) महाविद्यालयाबाहेर जुन्या वादातून एका १७ वर्षीय मुलावर चाकूने हल्ला करण्यात आल्याची घटना घडली.',
      'जखमी मुलाची प्रकृती स्थिर असून, घटनास्थळावरून फरार झालेल्या अल्पवयीन माजी विद्यार्थ्याचा शोध घेण्यासाठी पोलिसांनी विशेष पथके नेमली आहेत.',
    ],
  },

  {
    id: 'pune-airport-road-traffic-dec11',
    desk: 'pune',
    featured: false,
    categoryEn: 'Pune Traffic & Infrastructure',
    categoryMr: 'पुणे वाहतूक व पायाभूत सुविधा',
    locationEn: 'Lohegaon, Pune',
    locationMr: 'लोहगाव, पुणे',
    dateEn: 'December 11, 2026',
    dateMr: '११ डिसेंबर २०२६',
    headingEn: 'Commuters Slam Slow Road-Widening Work on Pune Airport Road Amid Daily Bottlenecks',
    headingMr: 'पुणे विमानतळ रस्त्याच्या संथगती रुंदीकरणामुळे प्रवासी त्रस्त; दररोजच्या वाहतूक कोंडीवर तीव्र नाराजी',
    subheadingEn: 'Frequent congestion and safety hazards prompt calls for urgent completion ahead of year-end travel rush.',
    subheadingMr: 'वर्षाअखेरीच्या प्रवासी गर्दीपूर्वी रस्ता दुरुस्ती व रुंदीकरणाचे काम तातडीने पूर्ण करण्याची मागणी.',
    photo: '/images/news/pune_metro_heritage.jpg',
    photoAltEn: 'Pune urban transit and road infrastructure',
    photoAltMr: 'पुणे शहर वाहतूक व रस्ते विकास',
    bodyEn: [
      'Daily commuters and flyers heading to Pune Lohegaon International Airport voiced strong frustration over slow-paced road-widening work causing severe bottlenecks and safety hazards.',
      'Citizen groups urged civic authorities to expedite surfacing and traffic management ahead of the late-December holiday travel surge.',
    ],
    bodyMr: [
      'पुण्यातील लोहगाव आंतरराष्ट्रीय विमानतळाकडे जाणाऱ्या रस्त्याचे रुंदीकरण संथगतीने सुरू असल्याने दररोज मोठ्या प्रमाणात वाहतूक कोंडी होत असून प्रवाशांनी तीव्र नाराजी व्यक्त केली आहे.',
      'डिसेंबरअखेरीच्या सुट्ट्यांच्या हंगामात प्रवाशांची गर्दी वाढण्यापूर्वी हे काम तातडीने पूर्ण करण्याची मागणी नागरिकांनी केली आहे.',
    ],
  },

  {
    id: 'pune-cjp-rally',
    desk: 'pune',
    featured: true,
    categoryEn: 'Civic Affairs',
    categoryMr: 'नागरी घडामोडी',
    locationEn: 'Pune',
    locationMr: 'पुणे',
    dateEn: 'August 2026',
    dateMr: 'ऑगस्ट २०२६',
    headingEn: "'We Are Here for the Future': Thousands March in Pune in Support of CJP",
    headingMr: '‘आम्ही भविष्यासाठी येथे आलो आहोत’: CJP च्या समर्थनार्थ पुण्यात सहस्रोंचा मोर्चा',
    subheadingEn: 'Braving heavy rain, students, doctors, lawyers, and citizens took to the streets in a remarkably peaceful and disciplined march.',
    subheadingMr: 'पावसाची पर्वा न करता विद्यार्थी, डॉक्टर, वकील आणि विविध क्षेत्रांतील नागरिक रस्त्यावर; कसलाही गोंधळ न घालता अत्यंत शिस्तबद्ध पद्धतीने आंदोलन.',
    photo: '/images/puneprotest.png',
    photoAltEn: 'Citizens marching in Pune',
    photoAltMr: 'पुण्यात नागरिकांचा शांततापूर्ण मोर्चा',
    bodyEn: [
      "Braving steady rainfall, thousands of residents from across Pune gathered to express solidarity with the Cockroach Janata Party (CJP), marching from Shaniwar Wada and Lal Mahal to the District Collector's Office.",
      'The march drew broad participation from students, lawyers, doctors, filmmakers, and professionals across every walk of life. Despite the massive turnout, the demonstration stood out for its calm discipline — with no disorder, unruly sloganeering, or disruption to public life.',
      'Volunteers distributed drinking water along the route while police personnel maintained traffic flow at major intersections. Students, senior citizens, and working professionals demanded systemic reform to end exam paper leaks and keep education affordable, before cleaning the surroundings at the Collector’s Office and dispersing peacefully.',
    ],
    bodyMr: [
      'पावसाची पर्वा न करता पुण्यात शहराच्या विविध भागांतून आलेल्या हजारो नागरिकांनी कॉकरोच जनता पार्टीला (CJP) पाठिंबा दर्शवण्यासाठी शनिवार वाडा, लाल महालमार्गे जिल्हाधिकारी कार्यालयापर्यंत विराट मोर्चा काढला.',
      'या मोर्चामध्ये विद्यार्थी, वकील, डॉक्टर, चित्रपट निर्माते आणि समाजातील प्रत्येक घटकातील व्यावसायिक मोठ्या संख्येने सहभागी झाले होते. प्रचंड गर्दी असतानाही कोणताही गोंधळ न होता अत्यंत शांततापूर्ण व शिस्तबद्ध पद्धतीने हा मोर्चा पार पडला.',
      'मोर्चाच्या मार्गावर स्वयंसेवकांनी पिण्याचे पाणी वाटले, तर पेपरफुटी रोखून शिक्षण व्यवस्था सुधारण्याची मागणी करण्यात आली. मोर्चा संपल्यानंतर स्वयंसेवकांनी परिसरात स्वच्छता करून गर्दी शिस्तबद्ध पद्धतीने विसर्जित केली.',
    ],
  },
  {
    id: 'pune-pcmc-tender-pmc-action',
    desk: 'pune',
    categoryEn: 'Civic & Infrastructure',
    categoryMr: 'नागरी व पायाभूत सुविधा',
    locationEn: 'Pune & Pimpri-Chinchwad',
    locationMr: 'पुणे व पिंपरी-चिंचवड',
    dateEn: 'December 8, 2026',
    dateMr: '८ डिसेंबर २०२६',
    headingEn: 'PCMC Scraps ₹500 Cr Cleaning Tender & Resolves Moshi Stir; PMC Acts Over Grand Tour Road Digging',
    headingMr: '५०० कोटींची सफाई निविदा रद्द : मोशी कचरा संकट निवळले; रस्तेखोदाईवर पुणे महापालिकेचा दणका',
    subheadingEn: 'Allied Digital Services faces legal action over unauthorized CCTV trenching as Hinjawadi residents protest Dec 7 Blue Ridge waste fire.',
    subheadingMr: 'परवानगीविना रस्ते खोदल्याबद्दल ‘अलाइड डिजिटल’वर कायदेशीर कारवाईचे आदेश; हिंजवडीतील कचरा आगीविरोधात रहिवाशांची जिल्हाधिकाऱ्यांकडे धाव.',
    bodyEn: [
      'Pimpri-Chinchwad Mayor Ravi Landge directed Municipal Commissioner Dr. Vijay Suryawanshi to scrap and re-invite a disputed ₹500-crore road-and-footpath cleaning tender across 10 wards, while brokering a written pact with Moshi villagers on waste decentralization, Ravet waste-to-energy progress, and biomining — ending a six-day garbage blockade.',
      'In Pune, the PMC ordered legal action against Allied Digital Services for allegedly excavating hundreds of kilometres of roads without prior permission during police CCTV trenching, including stretches slated for January 2027’s Pune Grand Tour cycling race (84 km resurfacing due this month). Hinjawadi Phase 1 Blue Ridge Township residents also petitioned the District Collector following a December 7 night garbage fire.',
    ],
    bodyMr: [
      'पिंपरी-चिंचवड महापालिकेच्या १० क्षेत्रीय कार्यालयांमधील रस्ते व पदपथ स्वच्छतेची ५०० कोटी रुपयांची वादग्रस्त निविदा तात्काळ रद्द करून नव्याने निविदा काढण्याचे निर्देश महापौर रवी लांडगे यांनी आयुक्त डॉ. विजय सूर्यवंशी यांना दिले आहेत. तसेच मोशी ग्रामस्थांना कचरा विकेंद्रीकरण, रावेत ऊर्जा प्रकल्प व बायोमायनिंगची लेखी हमी दिल्यानंतर सहा दिवसांचे कचरा आंदोलन मागे घेण्यात आले.',
      'दुसरीकडे, पुणे पोलिसांच्या सीसीटीव्ही प्रकल्पांतर्गत आणि जानेवारी २०२७ मधील ‘पुणे ग्रँड टूर’ सायकल स्पर्धेच्या मार्गांवर पूर्वपरवानगीविना रस्ते खोदल्याप्रकरणी पुणे महापालिकेने ‘अलाइड डिजिटल सर्व्हिसेस’विरुद्ध कायदेशीर कारवाईचे आदेश दिले आहेत. तसेच हिंजवडी फेज-१ मधील ब्ल्यू रिज परिसरात ७ डिसेंबरला रात्री लागलेल्या कचरा आगीविरोधात रहिवाशांनी जिल्हाधिकाऱ्यांकडे धाव घेतली आहे.',
    ],
  },
];

export function getArticlesByDesk(desk?: NewsDesk | 'all'): NewsArticle[] {
  if (!desk || desk === 'all') return NEWS_ARTICLES;
  return NEWS_ARTICLES.filter((a) => a.desk === desk);
}
