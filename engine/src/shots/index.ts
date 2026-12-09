// Shot registry: topic configs refer to these keys. Add a shot here to make it available to any topic.
import type React from 'react';
import type { ShotProps } from '../types';
import * as greg3 from './greg3';
import * as greg4 from './greg4';
import * as hour from './hour';
import * as day from './day';
import * as week from './week';
import * as month from './month';
import * as year from './year';
import * as lies from './lies';
import * as mall from './mall';
import * as bank from './bank';
import * as skip from './skip';
import * as dm from './dm';
import * as looks from './looks';
import * as gta from './gta';
import * as zd from './zd';
import * as greg from './greg';
import * as greg2 from './greg2';
import * as greg5 from './greg5';
import * as clay3 from './clay3';
import * as sit from './sit';
import * as sit2 from './sit2';
import * as rm2 from './rm2';
import * as greg6 from './greg6';
import * as greg7 from './greg7';
import * as greg8 from './greg8';
import * as rmtypes from './rmtypes';
import * as sittypes from './sittypes';
import * as myth from './myth';
import * as myth2 from './myth2';

const missing: React.FC<ShotProps> = () => null;

export const shots: Record<string, React.FC<ShotProps>> = {
  hookBedroom: hour.HookBedroom, hookEarth: hour.HookEarth,
  hourWake: hour.HourWake, hourPhone: hour.HourPhone, hourStreet: hour.HourStreet, hourShout: hour.HourShout,
  dayParty: day.DayParty, dayDrive: day.DayDrive, daySundae: day.DaySundae, dayLonely: day.DayLonely,
  weekGrid: week.WeekGrid, weekBlackout: week.WeekBlackout, weekFridge: week.WeekFridge, weekWater: week.WeekWater,
  monthNature: month.MonthNature, monthLight: month.MonthLight, monthSubway: month.MonthSubway, monthCat: month.MonthCat,
  yearTimelapse: year.YearTimelapse, yearOvergrown: year.YearOvergrown, yearDeer: year.YearDeer, yearStars: year.YearStars,
  outroGary: year.OutroGary, outroCta: year.OutroCta,
  lieMom: lies.LieMom, lieFriend: lies.LieFriend, lieBroke: lies.LieBroke, lieWorld: lies.LieWorld, lieChaos: lies.LieChaos,
  lieHaircut: lies.LieHaircut, lieLoophole: lies.LieLoophole, lieNods: lies.LieNods, lieLuxury: lies.LieLuxury,
  mallHook: mall.MallHook, mallDecide: mall.MallDecide, mallFine: mall.MallFine, mallExplore: mall.MallExplore, mallHeart: mall.MallHeart,
  mallHungry: mall.MallHungry, mallWait: mall.MallWait, mallDad: mall.MallDad, mallWeird: mall.MallWeird, mallNoExplain: mall.MallNoExplain,
  mallLeave: mall.MallLeave, mallGrandma: mall.MallGrandma, mallCanceled: mall.MallCanceled,
  bankHook: bank.BankHook, bankStare: bank.BankStare, bankInterview: bank.BankInterview, bankDate: bank.BankDate,
  bankHats: bank.BankHats, bankBill: bank.BankBill, bankThief: bank.BankThief, bankSafe: bank.BankSafe,
  skipHook: skip.SkipHook, skipMontage: skip.SkipMontage, skipDishes: skip.SkipDishes, skipAngry: skip.SkipAngry,
  skipCalendar: skip.SkipCalendar, skipWhisper: skip.SkipWhisper, skipMemories: skip.SkipMemories, skipOld: skip.SkipOld,
  dmHook: dm.DmHook, dmTeacherMom: dm.DmTeacherMom, dmGroup: dm.DmGroup, dmHeys: dm.DmHeys,
  dmWave: dm.DmWave, dmReading: dm.DmReading, dmNeverMind: dm.DmNeverMind, dmHang: dm.DmHang,
  looksTest: looks.LooksTest,
  gtaHook: gta.GtaHook, gtaNet: gta.GtaNet, gtaEmpty: gta.GtaEmpty, gtaDelivery: gta.GtaDelivery, gtaMoney: gta.GtaMoney,
  grOpening: greg.GrOpening, grRules: greg2.GrRules, grStats: greg2.GrStats, grMap: greg2.GrMap, grComment: greg2.GrComment, grName: greg2.GrName,
  grD2Hook: greg4.GrD2Hook, grD2Comments: greg4.GrD2Comments, grD2Problem: greg4.GrD2Problem, grD2Choice: greg4.GrD2Choice, grD2Cta: greg4.GrD2Cta, grD2Open: greg3.GrD2Open, grD2Theft: greg3.GrD2Theft, zdHook1: zd.ZdHook1, zdHook2: zd.ZdHook2,
  grD3Hook: greg5.GrD3Hook, grD3Reveal: greg5.GrD3Reveal, grD3Jobs: greg5.GrD3Jobs, grD3Problem: greg5.GrD3Problem, grD3Standoff: greg5.GrD3Standoff, grD3Cta: greg5.GrD3Cta,
  rmHook: clay3.RmHook, rmIntro: clay3.RmIntro, rmRules: clay3.RmRules, rmSearch: clay3.RmSearch, rmSuspects: clay3.RmSuspects, rmCamera: clay3.RmCamera, rmCta: clay3.RmCta,
  stHook: sit.StHook, stJordan: sit.StJordan, stMaya: sit.StMaya, stRules: sit.StRules, stTexts: sit.StTexts, stStakes: sit.StStakes, stChoice: sit.StChoice, stCta: sit.StCta,
  s2Cold: sit2.S2Cold, s2Reveal: sit2.S2Reveal, s2Wait: sit2.S2Wait, s2Reply: sit2.S2Reply, s2Advice: sit2.S2Advice, s2Stakes: sit2.S2Stakes, s2Cta: sit2.S2Cta,
  rm2Reveal: rm2.Rm2Reveal, rm2Twist: rm2.Rm2Twist, rm2Tori: rm2.Rm2Tori, rm2New: rm2.Rm2New, rm2Rent: rm2.Rm2Rent, rm2Cta: rm2.Rm2Cta,
  gr4Hook: greg6.Gr4Hook, gr4Tank: greg6.Gr4Tank, gr4Hero: greg6.Gr4Hero, gr4Casino: greg6.Gr4Casino, gr4Cta: greg6.Gr4Cta,
  gr5Reveal: greg7.Gr5Reveal, gr5Hire: greg7.Gr5Hire, gr5Jobs: greg7.Gr5Jobs, gr5Villain: greg7.Gr5Villain, gr5Cta: greg7.Gr5Cta,
  gr6Build: greg8.Gr6Build, gr6Flag: greg8.Gr6Flag, gr6Water: greg8.Gr6Water, gr6Cta: greg8.Gr6Cta,
  gr5Cold: greg7.Gr5Cold, gr5Housing: greg7.Gr5Housing, gr5CtaBuild: greg7.Gr5CtaBuild,
  rtOpen: rmtypes.RtOpen, rtDev: rmtypes.RtDev, rtMason: rmtypes.RtMason, rtKayla: rmtypes.RtKayla, rtTori: rmtypes.RtTori, rtCta: rmtypes.RtCta,
  tyOpen: sittypes.TyOpen, ty1: sittypes.Ty1, ty2: sittypes.Ty2, ty3: sittypes.Ty3, ty4: sittypes.Ty4, tyCta: sittypes.TyCta,
  gtaEconomy: gta.GtaEconomy, gtaLobby: gta.GtaLobby, gtaMaint: gta.GtaMaint, gtaOutside: gta.GtaOutside,
  mtQ: myth.MtQ, mtT: myth.MtT, mtA: myth.MtA, mtN: myth.MtN,
  m2Q: myth2.M2Q, m2T: myth2.M2T, m2A: myth2.M2A, m2N: myth2.M2N,
  lieAnnoying: lies.LieAnnoying, lieLeft: lies.LieLeft, lieCta: lies.LieCta,
};
