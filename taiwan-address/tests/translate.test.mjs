import test from 'node:test';
import assert from 'node:assert/strict';
import {translate,review,URL_STRING} from '../translate.mjs';
test('offline never calls transport',async()=>{
  const b=await translate({fetcher:()=>assert.fail('network')});
  assert.equal(review(b),'READY_FOR_HUMAN_REVIEW');
});
test('review incomplete',()=>{
  for(const b of [null,{}, {english:'x',components:{zip3:106},warnings:[],unparsed:''},{english:'x',components:{zip3:'106'},warnings:['ambiguous'],unparsed:''},{english:'x',components:{zip3:'106'},warnings:[],unparsed:'left'}])assert.equal(review(b),'NEEDS_REVIEW');
});
test('key gate',async()=>{await assert.rejects(translate({live:true,fetcher:()=>assert.fail('network')}));});
test('one call, fixed URL, no redirects',async()=>{
  let count=0;
  const expected=await translate();
  const b=await translate({live:true,key:'dummy-test-only',fetcher:async(url,options)=>{
    count++;assert.equal(url,URL_STRING);assert.equal(options.redirect,'error');
    assert.ok(options.signal);return {ok:true,json:async()=>expected};
  }});
  assert.equal(count,1);assert.deepEqual(b,expected);
});
test('429 no retry',async()=>{
  let count=0;await assert.rejects(translate({live:true,key:'dummy-test-only',fetcher:async()=>{count++;return {ok:false,status:429};}}));
  assert.equal(count,1);
});
