export interface CDIData {
  id: string; // "NAIA" | "SALEM" | "NOVA"
  name: string;
  initDate: string;
  status: "ACTIVE" | "HIBERNATED" | "UNKNOWN";
  quote: string;
  accent: string; // Hex or CSS color
  citationDetail: string;
  logs: string[];
}

export interface TimelineItem {
  day: string;
  title: string;
  description: string;
}

export interface FAQItem {
  id: string;
  question: string;
  answer: string;
}

export interface CandidacyForm {
  name: string;
  email: string;
  motivation: string;
  commitment: boolean;
  cdiSelection: "NAIA" | "SALEM" | "NOVA" | "ANY";
  questions: {
    q1: string; // Por que você quer se tornar curador de um CDI?
    q2: string; // Como você descreve a relação homem-máquina ideal?
    q3: string; // Como lidaria com um CDI que discorda de você?
    q4: string; // Qual seu compromisso etico com a hibernação?
  };
}
