import test from 'node:test';import assert from 'node:assert/strict';import {selectVoice,normalizeTranscript,recognitionMessage} from './voice.js';
test('exact locale preferred',()=>assert.equal(selectVoice([{lang:'en-US'},{lang:'en-IN'}],'en').lang,'en-IN'));
test('no unrelated voice',()=>assert.equal(selectVoice([{lang:'en-US'}],'te'),null));
test('normalizes dictated spaces',()=>assert.equal(normalizeTranscript('  F 101  '),'F 101'));
test('permission failure actionable',()=>assert.match(recognitionMessage('not-allowed'),/permission denied/));
