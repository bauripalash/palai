// @ts-check

import { FropsAoModel, FropsTrainer } from "./model.js";
import {nonull} from './utils.js';

/** @type {HTMLInputElement} */
var inputx = nonull(document.querySelector("#inp_x"));
/** @type {HTMLInputElement} */
var inputy = nonull(document.querySelector("#inp_y"));
/** @type {HTMLInputElement} */
var out = nonull(document.querySelector("#inp_result"));
/** @type {HTMLButtonElement} */
var add_action = nonull(document.querySelector("#add_btn"));

function useModel(){
	var trainer = new FropsTrainer();
	trainer.genDatas();
	trainer.train();
}

add_action?.addEventListener("click", useModel);
