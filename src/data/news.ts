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
 * News content cleared intentionally so the newsroom can start fresh.
 * Daily E-Paper (`/`) and Science (`/science`) remain active.
 */
export const NEWS_ARTICLES: NewsArticle[] = [];

export function getArticlesByDesk(desk?: NewsDesk | 'all'): NewsArticle[] {
  if (!desk || desk === 'all') return NEWS_ARTICLES;
  return NEWS_ARTICLES.filter((a) => a.desk === desk);
}
