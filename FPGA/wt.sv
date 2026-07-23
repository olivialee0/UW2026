//module for generating smooth PAM4 curve

// at every clk == 1, there's a transformation
module wt (
    input logic clk,
    input wire rst,
    input wire valid_in,
    input wire [1:0] data_in [MAX_CH], // input PAM4 bits, 0,1 depending on the two, i set up 0,1,2,or-> [00], [01], etc
    output logic [DATA_WIDTH-1:0] data_out [MAX_CH], // smooth PAM4
    output wire out_valid
);

    logic [1:0] prev; 
    logic [1:0] curr;
    logic [2:0] comb;

    initial begin
        // all 16 of these
        $readmemh("d0000.hex", mem0000)
        $readmemh("d0000.hex", mem0001)
        $readmemh("d0000.hex", d0000)
        $readmemh("d0000.hex", d0000)
        $readmemh("d0000.hex", d0000)
        $readmemh("d0000.hex", d0000)
        $readmemh("d0000.hex", d0000)

    logic [31:0] d0000 [0:15];
    //logic [3:0] addr; 

    always_ff @(posedge clk or posedge rst) begin 
        if (rst) begin
            prev <= 2'b00;
            curr <= 2'b00;
        end
        else begin
            prev <= curr
            curr <= data_in
        end

        comb <= prev | curr
    end


    // Load hex file
    always_comb begin
        case (comb)    
        4'b0000: d_out <= mem0000[addr]
        4'b0001:
        4'b0010:
    end

hex_out dut (

); 

