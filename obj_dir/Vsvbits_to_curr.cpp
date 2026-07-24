// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Model implementation (design independent parts)

#include "Vsvbits_to_curr__pch.h"

//============================================================
// Constructors

Vsvbits_to_curr::Vsvbits_to_curr(VerilatedContext* _vcontextp__, const char* _vcname__)
    : VerilatedModel{*_vcontextp__}
    , vlSymsp{new Vsvbits_to_curr__Syms(contextp(), _vcname__, this)}
    , rootp{&(vlSymsp->TOP)}
{
    // Register model with the context
    contextp()->addModel(this);
}

Vsvbits_to_curr::Vsvbits_to_curr(const char* _vcname__)
    : Vsvbits_to_curr(Verilated::threadContextp(), _vcname__)
{
}

//============================================================
// Destructor

Vsvbits_to_curr::~Vsvbits_to_curr() {
    delete vlSymsp;
}

//============================================================
// Evaluation function

#ifdef VL_DEBUG
void Vsvbits_to_curr___024root___eval_debug_assertions(Vsvbits_to_curr___024root* vlSelf);
#endif  // VL_DEBUG
void Vsvbits_to_curr___024root___eval_static(Vsvbits_to_curr___024root* vlSelf);
void Vsvbits_to_curr___024root___eval_initial(Vsvbits_to_curr___024root* vlSelf);
void Vsvbits_to_curr___024root___eval_settle(Vsvbits_to_curr___024root* vlSelf);
void Vsvbits_to_curr___024root___eval(Vsvbits_to_curr___024root* vlSelf);

void Vsvbits_to_curr::eval_step() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Vsvbits_to_curr::eval_step\n"); );
#ifdef VL_DEBUG
    // Debug assertions
    Vsvbits_to_curr___024root___eval_debug_assertions(&(vlSymsp->TOP));
#endif  // VL_DEBUG
    vlSymsp->__Vm_deleter.deleteAll();
    if (VL_UNLIKELY(!vlSymsp->__Vm_didInit)) {
        VL_DEBUG_IF(VL_DBG_MSGF("+ Initial\n"););
        Vsvbits_to_curr___024root___eval_static(&(vlSymsp->TOP));
        Vsvbits_to_curr___024root___eval_initial(&(vlSymsp->TOP));
        Vsvbits_to_curr___024root___eval_settle(&(vlSymsp->TOP));
        vlSymsp->__Vm_didInit = true;
    }
    VL_DEBUG_IF(VL_DBG_MSGF("+ Eval\n"););
    Vsvbits_to_curr___024root___eval(&(vlSymsp->TOP));
    // Evaluate cleanup
    Verilated::endOfEval(vlSymsp->__Vm_evalMsgQp);
}

//============================================================
// Events and timing
bool Vsvbits_to_curr::eventsPending() { return !vlSymsp->TOP.__VdlySched.empty() && !contextp()->gotFinish(); }

uint64_t Vsvbits_to_curr::nextTimeSlot() { return vlSymsp->TOP.__VdlySched.nextTimeSlot(); }

//============================================================
// Utilities

const char* Vsvbits_to_curr::name() const {
    return vlSymsp->name();
}

//============================================================
// Invoke final blocks

void Vsvbits_to_curr___024root___eval_final(Vsvbits_to_curr___024root* vlSelf);

VL_ATTR_COLD void Vsvbits_to_curr::final() {
    contextp()->executingFinal(true);
    Vsvbits_to_curr___024root___eval_final(&(vlSymsp->TOP));
    contextp()->executingFinal(false);
}

//============================================================
// Implementations of abstract methods from VerilatedModel

const char* Vsvbits_to_curr::hierName() const { return vlSymsp->name(); }
const char* Vsvbits_to_curr::modelName() const { return "Vsvbits_to_curr"; }
unsigned Vsvbits_to_curr::threads() const { return 1; }
void Vsvbits_to_curr::prepareClone() const { contextp()->prepareClone(); }
void Vsvbits_to_curr::atClone() const {
    contextp()->threadPoolpOnClone();
}
