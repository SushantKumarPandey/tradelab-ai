export interface Price { symbol: string; price: string | null }
export interface Portfolio { cash: string; invested: string; positions: Array<{symbol:string;quantity:string;avg_price:string}> }
