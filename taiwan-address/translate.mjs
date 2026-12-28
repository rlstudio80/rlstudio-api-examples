import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
export const HOST = 'taiwan-address-to-english-translator-postal-code.p.rapidapi.com';
export const SAMPLE = '台北市大安區金山南路二段55號';
const fixture = new URL('./fixtures/documented-example.json',import.meta.url);
export const URL_STRING = 'https://'+HOST+'/v1/translate?'+new URLSearchParams({address:SAMPLE,country:'true',style:'post',include_village:'false'});
export function review(b){
  if (!b || typeof b.english !== 'string' || !b.english.trim() ||
      typeof b.components?.zip3 !== 'string' || !/^[0-9]{3}$/.test(b.components.zip3) ||
      !Array.isArray(b.warnings) || b.warnings.length !== 0 || b.unparsed !== '') return 'NEEDS_REVIEW';
  return 'READY_FOR_HUMAN_REVIEW';
}
export async function translate({live=false,key,fetcher=globalThis.fetch}={}){
  if(!live) return JSON.parse(await readFile(fixture,'utf8'));
  if(!key) throw Error('RAPIDAPI_KEY required');
  const resp=await fetcher(URL_STRING,{headers:{'X-RapidAPI-Key':key,'X-RapidAPI-Host':HOST},redirect:'error',signal:AbortSignal.timeout(15000)});
  if(!resp.ok) throw Error('HTTP unsuccessful');
  return resp.json();
}
async function main(){
  let args=process.argv.slice(2);
  if(args.length>1 || (args.length===1 && args[0]!=='--live')){console.error('Usage: node translate.mjs [--live]');process.exitCode=2;return;}
  try{
    const b=await translate({live:args.length===1,key:process.env.RAPIDAPI_KEY});
    console.log(JSON.stringify({mode:args.length?'live':'documented_fixture',review:review(b),response:b},null,2));
    if(review(b)!=='READY_FOR_HUMAN_REVIEW')process.exitCode=1;
  }catch{console.error('Request or fixture failed; stop and inspect configuration, quota or HTTP error. No retry was attempted.');process.exitCode=1;}
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href)await main();
