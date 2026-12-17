import {describe,it,expect} from 'vitest'
describe('smoke',()=>{it('euro format',()=>{expect(new Intl.NumberFormat('de-DE',{style:'currency',currency:'EUR'}).format(10000)).toContain('10.000')})})
