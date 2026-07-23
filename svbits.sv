// bits
// bits_set
// at each clk == 1, a bit comes in (= data_in)
// merge the two as a bus and use case to determine whether that binary is 0,1,2, or 3 (not really necessary)

module bits (
    input logic clk,
    input logic rst,
    input logic data_in,
    input logic ready,
    output logic [1:0] data_out
);

    logic first_bit;
    logic count;

    always_ff @(posedge clk) begin
        if (rst) begin
            first_bit <= 1'b0;
            data_out <= 2'b00;
            count <= 1'b0;
        end
        if (ready == 1) begin
            data_out <= 'x;
        end
        else begin
            if (count ==0) begin
                first_bit <= data_in;
                count <= 1'b1;
            end
            else begin
                data_out <= {first_bit, data_in};
                count <= 1'b0;
            end
        end
    end


    
    
endmodule


