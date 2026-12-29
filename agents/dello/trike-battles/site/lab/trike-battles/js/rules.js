// Trike Battles: every number of the game in one place. The page and the server read the same file.
export const VERSION = 1, DT = 1 / 30, SCALE = 1.5;          // one step of the game, and how much bigger the Trike is than in the Mall
export const TOWN_R = 138;
export const T = {                                            // the Trike
  walk: 2.1, run: 6.0, charge: 9.0, acc: 5.2, stop: 11, turn: 1.15,
  bump: [[4.7, 1.45], [1.5, 2.15], [-1.8, 2.15]],            // circles along its body: how far forward, how wide
  hp: [0, 600, 900, 1300], legs: [0, 1, 1.12, 1.25], sight: 1,
  muzzle: [1.5, 5.0, 2.7], yaw: 1.25, down: 12, safe: 12, mendWait: 7, mend: [0, 7, 11, 16], chest: [0, 120, 240, 480] };
export const GUN = [null, { dmg: 13, gap: .24, heat: .055 }, { dmg: 16, gap: .19, heat: .042 }, { dmg: 20, gap: .15, heat: .032 }], BOLT = { v: 75, life: 1.25, cool: .34 };
export const THUMP = [null, { dmg: 90, r: 6, gap: 5.5 }, { dmg: 130, r: 7, gap: 4.6 }, { dmg: 180, r: 8.5, gap: 3.8 }], SHELL = { g: 14, max: 80, min: 12 };
export const RAM = { dmg: [55, 105, 165, 235], time: 1.7, gap: 5.5, need: 5 };
export const P = { walk: 2.6, run: 4.8, r: .32, hp: 100, pack: 30, slow: .38, wake: 4, up: 2.6, hit: 34, reach: 1.9, mend: 6 };   // people
export const OPEN = { crate: 1.1, toolbox: 1.4, cells: 1.8, safe: 7, door: 4.5, steal: 2.6 };                                // seconds
export const KINDS = ['s', 'p', 'c'], KNAME = { s: 'scrap', p: 'parts', c: 'cells' };
export const FRONT = { board: 110, barn: 130, plaster: 140, tin: 170, steel: 170, brick: 230, stone: 520 };                    // how much each kind of wall takes
export const REFILL = 200;                                                                                                  // seconds until a raided building is full again
export const PROPS = { crate: { hp: 10, r: .55, h: 1, s: 2 }, bigcrate: { hp: 26, r: .9, h: 1.6, s: 5 }, barrel: { hp: 8, r: .42, h: 1.1, boom: 1 }, cart: { hp: 26, r: 1.0, h: 1.1, s: 3 }, fence: { hp: 8, r: 1.4, h: 1.2 }, pole: { hp: 26, r: .3, h: 7 }, truck: { hp: 130, r: 2.2, h: 2.4, s: 14, p: 4 }, tank: { hp: 60, r: 1.2, h: 3.4 }, target: { hp: 10, r: .6, h: 2 }, block: { hp: 90, r: .8, h: .9 }, drone: { hp: 10, r: .6, h: 1 } };
// what the workbench sells: each level's price and what it says
export const SHOP = {
  armor: { name: 'Armor', max: 3, start: 1, cost: [, , { s: 45, p: 10 }, { s: 130, p: 35, c: 14 }], say: ['', 'Scrap plates', 'Field plates: half again as tough', 'Heavy plates: twice as tough as scrap'] },
  bolts: { name: 'Bolt cannons', max: 3, start: 1, cost: [, , { s: 25, p: 18 }, { s: 70, p: 45, c: 16 }], say: ['', 'Twin bolts', 'Quicker, harder, cooler', 'Much quicker and harder'] },
  thump: { name: 'Thumper', max: 3, start: 0, cost: [, { s: 40, p: 12, c: 4 }, { s: 80, p: 30, c: 12 }, { s: 140, p: 55, c: 26 }], say: ['Not built yet', 'Lobs a shell over walls', 'Bigger shells, loads quicker', 'The big one'] },
  ram: { name: 'Ram', max: 3, start: 0, cost: [, { s: 35 }, { s: 85, p: 18 }, { s: 150, p: 40, c: 10 }], say: ['Bare horns', 'Scrap caps on the horns', 'Forged caps', 'Brass-edged breaker'] },
  legs: { name: 'Legs', max: 3, start: 1, cost: [, , { p: 26, c: 6 }, { s: 40, p: 55, c: 20 }], say: ['', 'Standard legs', 'Boosters: 12% faster', 'Big boosters: 25% faster'] },
  house: { name: 'House', max: 3, start: 1, cost: [, , { s: 60, p: 12 }, { s: 150, p: 45, c: 18 }], say: ['', 'A shack. The chest holds 120', 'A proper cabin. The chest holds 240, mends faster', 'The proud one. The chest holds 480, mends fastest'] } };
export const UP = Object.keys(SHOP);
// the deck of the house, in the Trike's own axes: x = its left, z = forward. Boxes: x0, x1, z0, z1
export const DECK = { y: 5.2, x: 2.06, z0: -4.0, z1: .6, walls: [[-2.4, -.475, -.2, -.12], [.475, 2.4, -.2, -.12], [-2.4, -.475, -3.28, -3.2], [.475, 2.4, -3.28, -3.2], [1.95, 2.5, -3.28, -.12], [-2.5, -1.95, -3.28, -.12]], things: [[1.04, 1.95, -2.34, -.24], [-1.95, -1.28, -1.62, -.28], [-1.9, -1.08, -3.18, -2.14], [1.16, 1.95, -3.2, -2.42], [-.2, .2, .22, .6]],
  seat: [0, .25], bunk: [1.5, -1.3], up: [.7, -1.3], bench: [-.96, -.95], chest: [-.70, -2.66], ladder: [2.05, -4.3], porch: [1.35, -3.72] };
export const MODES = ['walk', 'way', 'drive', 'open', 'ko', 'wake', 'roof'], F = { run: 1, fire: 2, lob: 4, ram: 8 };   // what a person is doing; which buttons are down
export const COLORS = ['#d9482f', '#2f7fd9', '#e0a92b', '#3aa655', '#9a5bd1', '#e06aa0', '#22a5a0', '#d9772b', '#7d8a2e', '#5a6bd6', '#b8452f', '#e8e2cf'];
const A1 = 'Rusty Dusty Brave Quiet Lucky Copper Thunder Marble Sunny Crooked Iron Clover Amber Wild Muddy Silver Bramble Cinder Maple Stormy'.split(' '), A2 = 'Badger Heron Biscuit Lantern Otter Comet Pickle Falcon Turnip Moose Kettle Sparrow Boulder Fiddle Gecko Walnut Rooster Bison Button Magpie'.split(' ');
export const nameOf = n => A1[n % 20] + ' ' + A2[Math.floor(n / 20) % 20], NAMES = 400;
export const SIGNS = ['Hi!', 'Truce?', 'Help!', 'Thanks!'];
export const add3 = (a, b, k = 1) => { for (const q of KINDS) a[q] += (b[q] || 0) * k; return a; }, sum3 = a => a.s + a.p + a.c, none = () => ({ s: 0, p: 0, c: 0 });
export const can = (have, cost) => KINDS.every(k => have[k] >= (cost[k] || 0));
